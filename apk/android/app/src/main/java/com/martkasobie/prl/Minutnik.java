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
import android.net.Uri;
import android.os.Build;
import androidx.core.app.NotificationCompat;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * Minutnik nie trzyma aplikacji przy życiu. Odliczanie rysuje system (chronometr w powiadomieniu), a o końcu
 * przypomina budzik systemowy. Dzięki temu dzwoni i wyłącza skupienie także wtedy, gdy aplikacja jest zamknięta.
 */
final class Minutnik {

    static final String AKCJA_KONIEC = "com.martkasobie.prl.MINUTNIK_KONIEC";
    static final String AKCJA_ODSWIEZ = "com.martkasobie.prl.ODSWIEZ_WIDZETY";
    private static final String KANAL_BIEG = "minutnik", KANAL_KONIEC = "minutnik_koniec";
    private static final int ID_BIEG = 900001, ID_KONIEC = 900002;

    private Minutnik() {}

    static SharedPreferences stan(Context c) {
        return c.getSharedPreferences("minutnik", Context.MODE_PRIVATE);
    }

    static boolean biegnie(Context c) {
        return stan(c).getLong("koniec", 0) > System.currentTimeMillis();
    }

    static void start(Context c, String tytul, long start, long koniec, boolean skupienie) {
        SharedPreferences s = stan(c);
        // strona po każdym otwarciu przypomina o minutniku; po dzwonku nie ma już czego włączać
        if (koniec <= System.currentTimeMillis()) {
            if (s.getLong("koniec", 0) != 0) koniec(c);
            return;
        }
        s.edit().putString("tytul", tytul).putLong("start", start).putLong("koniec", koniec).putBoolean("chceSkupienie", skupienie).apply();
        menedzer(c).cancel(ID_KONIEC);
        if (skupienie) wlaczSkupienie(c); else wylaczSkupienie(c);
        ustawBudzik(c, koniec);
        pokaz(c);
        Widzet.odswiezWszystkie(c);
    }

    static void stop(Context c) {
        SharedPreferences s = stan(c);
        wylaczSkupienie(c);
        if (s.getLong("koniec", 0) != 0) budziki(c).cancel(zamiarKonca(c));
        s.edit().remove("koniec").remove("start").apply();
        menedzer(c).cancel(ID_BIEG);
        menedzer(c).cancel(ID_KONIEC);
        Widzet.odswiezWszystkie(c);
    }

    /** Norma wybiła: najpierw głos wraca, potem dzwonek. Minuty dalej liczy strona, aż do naciśnięcia Stop. */
    static void koniec(Context c) {
        SharedPreferences s = stan(c);
        if (s.getLong("koniec", 0) == 0) return;
        wylaczSkupienie(c);
        long min = Math.max(1, Math.round((s.getLong("koniec", 0) - s.getLong("start", 0)) / 60000.0));
        s.edit().remove("koniec").apply();
        menedzer(c).cancel(ID_BIEG);
        kanaly(c);
        Notification n = new NotificationCompat.Builder(c, KANAL_KONIEC)
            .setSmallIcon(R.drawable.ic_powiadomienie)
            .setColor(c.getColor(R.color.prl_czerwony))
            .setContentTitle("NORMA WYKONANA • " + s.getString("tytul", ""))
            .setContentText(min + " min za Tobą. Zapisz wynik albo pracuj dalej.")
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setPriority(NotificationCompat.PRIORITY_MAX)
            .setAutoCancel(true)
            .setContentIntent(otworz(c, "dyscyplina"))
            .addAction(0, "Zapisz i zakończ", otworz(c, "stop"))
            .build();
        zglos(c, ID_KONIEC, n);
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
        }
    }

    private static void pokaz(Context c) {
        kanaly(c);
        SharedPreferences s = stan(c);
        long koniec = s.getLong("koniec", 0);
        String doKiedy = new SimpleDateFormat("HH:mm", Locale.ROOT).format(new Date(koniec));
        Notification n = new NotificationCompat.Builder(c, KANAL_BIEG)
            .setSmallIcon(R.drawable.ic_powiadomienie)
            .setColor(c.getColor(R.color.prl_czerwony))
            .setContentTitle(s.getString("tytul", ""))
            .setContentText("Dzwonek o " + doKiedy + (s.getBoolean("skupienie", false) ? " • skupienie: telefon wyciszony" : ""))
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
            .build();
        zglos(c, ID_BIEG, n);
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

    private static void kanaly(Context c) {
        NotificationChannel b = new NotificationChannel(KANAL_BIEG, "Minutnik – odliczanie", NotificationManager.IMPORTANCE_LOW);
        b.setShowBadge(false);
        NotificationChannel k = new NotificationChannel(KANAL_KONIEC, "Minutnik – dzwonek", NotificationManager.IMPORTANCE_HIGH);
        k.setSound(
            Uri.parse("android.resource://" + c.getPackageName() + "/" + R.raw.dzwonek),
            new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build()
        );
        k.enableVibration(true);
        k.setVibrationPattern(new long[] { 0, 400, 200, 400, 200, 800 });
        k.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        menedzer(c).createNotificationChannel(b);
        menedzer(c).createNotificationChannel(k);
    }

    private static NotificationManager menedzer(Context c) {
        return c.getSystemService(NotificationManager.class);
    }

    private static AlarmManager budziki(Context c) {
        return c.getSystemService(AlarmManager.class);
    }
}
