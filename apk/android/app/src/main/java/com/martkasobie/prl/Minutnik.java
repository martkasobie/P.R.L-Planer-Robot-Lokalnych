package com.martkasobie.prl;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.media.AudioAttributes;
import android.media.Ringtone;
import android.media.RingtoneManager;
import android.net.Uri;
import android.os.Build;
import androidx.core.app.NotificationCompat;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * Sam minutnik nie potrzebuje żadnej zgody: gdy brakuje budzików albo powiadomień, czasu pilnuje i dzwoni usługa (zob. Skupienie).
 * Ze zgodami usługa działa tylko w czasie skupienia. Odliczanie rysuje system (chronometr w powiadomieniu), a o końcu
 * przypomina budzik systemowy. Dzięki temu dzwoni i wyłącza skupienie także wtedy, gdy aplikacja jest zamknięta.
 */
final class Minutnik {

    static final String AKCJA_KONIEC = "com.martkasobie.prl.MINUTNIK_KONIEC";
    static final String AKCJA_ODSWIEZ = "com.martkasobie.prl.ODSWIEZ_WIDZETY";
    static final String AKCJA_TARCZA = "com.martkasobie.prl.TARCZA";
    static final String AKCJA_CISZA = "com.martkasobie.prl.ALARM_CISZA";
    private static final String KANAL_BIEG = "minutnik", KANAL_KONIEC = "minutnik_koniec", KANAL_CICHY = "minutnik_koniec_cichy";
    static final int ID_BIEG = 900001;
    private static final int ID_KONIEC = 900002;
    /** Tak długo dzwoni alarm, jeśli nikt go nie wyłączy. */
    static final long ALARM_MS = 60000;

    private Minutnik() {}

    static SharedPreferences stan(Context c) {
        return c.getSharedPreferences("minutnik", Context.MODE_PRIVATE);
    }

    static boolean biegnie(Context c) {
        return stan(c).getLong("koniec", 0) > System.currentTimeMillis();
    }

    static void start(Context c, String id, String tytul, long start, long koniec, boolean skupienie, boolean tykanie, boolean blokada) {
        SharedPreferences s = stan(c);
        // strona po każdym otwarciu przypomina o minutniku; po dzwonku nie ma już czego włączać
        if (koniec <= System.currentTimeMillis()) {
            if (s.getLong("koniec", 0) != 0) koniec(c);
            return;
        }
        s.edit().putString("id", id).putBoolean("tykanie", tykanie).putBoolean("blokada", blokada).putString("tytul", tytul).putLong("start", start).putLong("koniec", koniec).putBoolean("chceSkupienie", skupienie).apply();
        menedzer(c).cancel(ID_KONIEC);
        if (skupienie) wlaczSkupienie(c); else wylaczSkupienie(c);
        ustawBudzik(c, koniec);
        pokaz(c);
        Skupienie.wlacz(c, false); // także zwykłego minutnika pilnuje usługa: tylko ona zadzwoni przy wyciszonym telefonie
        Widzet.odswiezWszystkie(c);
    }

    static void stop(Context c) {
        SharedPreferences s = stan(c);
        long koniec = s.getLong("koniec", 0);
        if (koniec == 0) return; // czas już minął: alarm może jeszcze dzwonić i nie wolno go tu uciszyć
        if (koniec <= System.currentTimeMillis()) {
            koniec(c);
            return;
        }
        Skupienie.wylacz(c);
        wylaczSkupienie(c);
        budziki(c).cancel(zamiarKonca(c));
        s.edit().remove("koniec").remove("start").apply();
        menedzer(c).cancel(ID_BIEG);
        cisza(c);
        Widzet.odswiezWszystkie(c);
    }

    /** Bez budzików co do sekundy alarm by się spóźnił, a bez powiadomień nie miałby jak dzwonić w kółko. */
    static boolean bezZgod(Context c) {
        return !menedzer(c).areNotificationsEnabled() || (Build.VERSION.SDK_INT >= 31 && !budziki(c).canScheduleExactAlarms());
    }

    static void cisza(Context c) {
        Skupienie.milcz();
        menedzer(c).cancel(ID_KONIEC);
    }

    /** Czas minął: głos wraca, blokada znika, dzwoni alarm, a nawyk jest zaliczony. W aktach zapisze go strona przy otwarciu. */
    static void koniec(Context c) {
        SharedPreferences s = stan(c);
        long koniec = s.getLong("koniec", 0);
        if (koniec == 0) return;
        long min = Math.max(1, Math.round((koniec - s.getLong("start", 0)) / 60000.0));
        s.edit().remove("koniec").apply();
        budziki(c).cancel(zamiarKonca(c));
        boolean sama = Skupienie.dzwon(); // powiadomienie dzwoni samo tylko wtedy, gdy telefon zamknął usługę
        if (!sama) Skupienie.wylacz(c);
        wylaczSkupienie(c);
        if (!sama) menedzer(c).cancel(ID_BIEG);
        kanaly(c);
        PendingIntent cichy = PendingIntent.getBroadcast(c, 3, new Intent(c, Zdarzenia.class).setAction(AKCJA_CISZA), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        Notification n = new NotificationCompat.Builder(c, sama ? KANAL_CICHY : KANAL_KONIEC)
            .setSmallIcon(R.drawable.ic_powiadomienie)
            .setColor(c.getColor(R.color.prl_czerwony))
            .setContentTitle("CZAS MINĄŁ • " + s.getString("tytul", ""))
            .setContentText(min + " min zaliczone.")
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setPriority(NotificationCompat.PRIORITY_MAX)
            .setAutoCancel(true)
            .setTimeoutAfter(ALARM_MS)
            .setContentIntent(otworz(c, "dyscyplina"))
            .setDeleteIntent(cichy)
            .addAction(0, "Wyłącz alarm", cichy)
            .build();
        if (!sama) n.flags |= Notification.FLAG_INSISTENT; // dzwoni w kółko, aż ktoś wyłączy
        if (menedzer(c).areNotificationsEnabled()) {
            zglos(c, sama ? ID_BIEG : ID_KONIEC, n); // powiadomienie usługi zmienia się z odliczania w alarm
        } else if (!sama) {
            Ringtone r = RingtoneManager.getRingtone(c, dzwonek(c)); // usługa nie działa: niech chociaż raz zadzwoni
            if (r != null) {
                r.setAudioAttributes(ALARM);
                r.play();
            }
        }
        Widzet.zaliczony(c, s.getString("id", ""));
        Widzet.odswiezWszystkie(c);
    }

    /** Po ponownym uruchomieniu telefonu budziki znikają, a wyciszenie mogłoby zostać włączone. */
    static void poRestarcie(Context c) {
        long koniec = stan(c).getLong("koniec", 0);
        if (koniec == 0) {
            wylaczSkupienie(c);
        } else if (koniec <= System.currentTimeMillis()) {
            koniec(c);
        } else {
            ustawBudzik(c, koniec);
            pokaz(c);
            Skupienie.wlacz(c, true);
        }
    }

    private static void pokaz(Context c) {
        zglos(c, ID_BIEG, powiadomienie(c));
    }

    static Notification powiadomienie(Context c) {
        kanaly(c);
        SharedPreferences s = stan(c);
        long koniec = s.getLong("koniec", 0);
        String doKiedy = new SimpleDateFormat("HH:mm", Locale.ROOT).format(new Date(koniec));
        return new NotificationCompat.Builder(c, KANAL_BIEG)
            .setSmallIcon(R.drawable.ic_powiadomienie)
            .setColor(c.getColor(R.color.prl_czerwony))
            .setContentTitle(s.getString("tytul", ""))
            .setContentText("Alarm o " + doKiedy + (s.getBoolean("chceSkupienie", false) ? " • pełne skupienie" : ""))
            .setCategory(NotificationCompat.CATEGORY_STOPWATCH)
            .setOngoing(true)
            .setSilent(true)
            .setWhen(koniec)
            .setShowWhen(true)
            .setUsesChronometer(true)
            .setChronometerCountDown(true)
            .setTimeoutAfter(Math.max(1000, koniec - System.currentTimeMillis() + 60000))
            .setContentIntent(otworz(c, "dyscyplina"))
            .addAction(0, "Zakończ", otworz(c, "stop"))
            .setForegroundServiceBehavior(NotificationCompat.FOREGROUND_SERVICE_IMMEDIATE)
            .build();
    }

    private static void zglos(Context c, int id, Notification n) {
        try {
            menedzer(c).notify(id, n);
        } catch (SecurityException e) {
            // brak zgody na powiadomienia; minutnik w aplikacji i skupienie działają dalej
        }
    }

    // ---- skupienie = „Nie przeszkadzać”; wyjątki (np. ulubione kontakty) bierze z ustawień telefonu
    private static void wlaczSkupienie(Context c) {
        NotificationManager m = menedzer(c);
        SharedPreferences s = stan(c);
        if (!m.isNotificationPolicyAccessGranted() || s.getBoolean("skupienie", false)) return;
        if (m.getCurrentInterruptionFilter() != NotificationManager.INTERRUPTION_FILTER_ALL) return; // już wyciszone przez kogoś innego
        m.setInterruptionFilter(NotificationManager.INTERRUPTION_FILTER_PRIORITY);
        s.edit().putBoolean("skupienie", true).apply();
    }

    private static void wylaczSkupienie(Context c) {
        NotificationManager m = menedzer(c);
        SharedPreferences s = stan(c);
        if (!s.getBoolean("skupienie", false)) return;
        if (m.isNotificationPolicyAccessGranted()) m.setInterruptionFilter(NotificationManager.INTERRUPTION_FILTER_ALL);
        s.edit().putBoolean("skupienie", false).apply();
    }

    // ---- budzik
    private static void ustawBudzik(Context c, long koniec) {
        AlarmManager a = budziki(c);
        PendingIntent p = zamiarKonca(c);
        if (Build.VERSION.SDK_INT < 31 || a.canScheduleExactAlarms()) {
            a.setAlarmClock(new AlarmManager.AlarmClockInfo(koniec, otworz(c, "dyscyplina")), p);
        } else {
            a.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, koniec, p);
        }
        // poniżej godziny zegar na widżecie ma o dwa bębenki mniej
        long godzina = koniec - 3600000 + 300;
        if (godzina > System.currentTimeMillis()) {
            Intent i = new Intent(c, Zdarzenia.class).setAction(AKCJA_ODSWIEZ);
            a.setAndAllowWhileIdle(AlarmManager.RTC, godzina, PendingIntent.getBroadcast(c, 2, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        }
    }

    private static PendingIntent zamiarKonca(Context c) {
        Intent i = new Intent(c, Zdarzenia.class).setAction(AKCJA_KONIEC);
        return PendingIntent.getBroadcast(c, 1, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    static PendingIntent otworz(Context c, String cel) {
        Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("prl://otworz/" + cel), c, MainActivity.class).addFlags(
            Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP
        );
        return PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    static final AudioAttributes ALARM = new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build();

    private static Uri dzwonek(Context c) {
        return Uri.parse("android.resource://" + c.getPackageName() + "/" + R.raw.dzwonek);
    }

    private static void kanaly(Context c) {
        NotificationChannel b = new NotificationChannel(KANAL_BIEG, "Minutnik – odliczanie", NotificationManager.IMPORTANCE_LOW);
        b.setShowBadge(false);
        NotificationChannel k = new NotificationChannel(KANAL_KONIEC, "Minutnik – alarm", NotificationManager.IMPORTANCE_HIGH);
        k.setSound(
            dzwonek(c),
            ALARM
        );
        k.enableVibration(true);
        k.setVibrationPattern(new long[] { 0, 400, 200, 400, 200, 800 });
        k.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        // samo okienko alarmu, dźwięk i wibracje daje usługa
        NotificationChannel q = new NotificationChannel(KANAL_CICHY, "Minutnik – okienko alarmu", NotificationManager.IMPORTANCE_HIGH);
        q.setSound(null, null);
        q.enableVibration(false);
        q.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        menedzer(c).createNotificationChannel(b);
        menedzer(c).createNotificationChannel(k);
        menedzer(c).createNotificationChannel(q);
    }

    private static NotificationManager menedzer(Context c) {
        return c.getSystemService(NotificationManager.class);
    }

    private static AlarmManager budziki(Context c) {
        return c.getSystemService(AlarmManager.class);
    }
}
