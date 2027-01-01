package com.martkasobie.prl;

import android.app.AppOpsManager;
import android.app.Service;
import android.app.usage.UsageEvents;
import android.app.usage.UsageStatsManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.content.pm.ServiceInfo;
import android.graphics.Color;
import android.graphics.PixelFormat;
import android.media.AudioAttributes;
import android.media.AudioFormat;
import android.media.AudioManager;
import android.media.AudioTrack;
import android.media.MediaPlayer;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;
import android.os.PowerManager;
import android.os.Process;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.provider.AlarmClock;
import android.provider.Settings;
import android.telecom.TelecomManager;
import android.util.Log;
import android.view.Gravity;
import android.view.View;
import android.view.WindowManager;
import android.widget.LinearLayout;
import android.widget.TextView;
import androidx.core.app.ServiceCompat;
import java.io.InputStream;
import java.util.HashSet;
import java.util.Locale;
import java.util.Set;

/**
 * Pełne skupienie na czas minutnika: tyka zegar (także przy zgaszonym ekranie), a otwarcie innej aplikacji zawraca do planera.
 * Zawsze wolno zadzwonić, odebrać rozmowę i wyłączyć budzik. Kończy się samo razem z minutnikiem albo po naciśnięciu Stop.
 * Ta sama usługa pilnuje zwykłego minutnika: wtedy niczego nie blokuje, a tyka tylko, gdy ktoś tego chce. Dzwoni zawsze.
 */
public class Skupienie extends Service {

    private static final String ZNAK = "PRL-skupienie", ROZRUCH = "rozruch";
    private static final long CO_ILE = 450;
    /** Chwila spokoju, gdy sama aplikacja otwiera ustawienia telefonu. */
    private static volatile long przepustkaDo = 0;
    private static volatile Skupienie dziala = null;

    private final Handler petla = new Handler(Looper.getMainLooper());
    private final Runnable powrot = () -> otworz(new Intent(this, MainActivity.class).setAction(Intent.ACTION_MAIN).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP));
    private final Set<String> wolno = new HashSet<>();
    private AudioTrack zegar;
    /** Czyim głosem teraz tyka. */
    private String tykaJak = "";
    private MediaPlayer alarm;
    /** Głośność budzika sprzed alarmu, -1 gdy jej nie ruszaliśmy. */
    private int glosnosc = -1;
    private PowerManager.WakeLock czuwanie;
    private View zaslona;
    private TextView zostalo;
    private long tarczaOd = 0, zaslonaOd = 0, czytaneDo = 0;
    private String wierzch = "";

    // ---- włączanie i wyłączanie
    static void wlacz(Context c, boolean poRozruchu) {
        try {
            c.startForegroundService(new Intent(c, Skupienie.class).putExtra(ROZRUCH, poRozruchu));
        } catch (Exception e) {
            Log.w(ZNAK, "Nie udało się włączyć: " + e); // minutnik i wyciszenie działają bez tego
        }
    }

    static void wylacz(Context c) {
        // usługi, która dopiero wstaje, nie wolno zatrzymać z zewnątrz; ta sama sprawdzi, że minutnik już nie biegnie
        if (dziala != null) dziala.stopSelf();
    }

    /**
     * Alarm dzwoni w kółko przez minutę albo do wyłączenia. Gra jak budzik, więc słychać go także przy wyciszonym telefonie.
     * Zwraca false, gdy usługa nie działa.
     */
    static boolean dzwon() {
        Skupienie s = dziala;
        if (s == null) return false;
        s.petla.removeCallbacksAndMessages(null);
        s.schowaj();
        s.ucisz();
        if (s.alarm != null) return true;
        try {
            String jak = Dzwieki.styl(s);
            Log.i(ZNAK, "alarm jak " + jak);
            s.alarm = MediaPlayer.create(s, Dzwieki.alarm(jak), Minutnik.ALARM, s.getSystemService(AudioManager.class).generateAudioSessionId());
            s.alarm.setWakeMode(s, PowerManager.PARTIAL_WAKE_LOCK);
            s.alarm.setLooping(true);
            s.podglosnij();
            s.alarm.start();
            s.getSystemService(Vibrator.class).vibrate(VibrationEffect.createWaveform(new long[] { 0, 400, 200, 400, 200, 800, 1000 }, 0), Minutnik.ALARM);
        } catch (Exception e) {
            Log.w(ZNAK, "Alarm nie zadzwonił: " + e);
            if (s.alarm == null) return false;
        }
        s.petla.postDelayed(s::stopSelf, Minutnik.ALARM_MS);
        return true;
    }

    /** Zmiana widżetu w trakcie odliczania zmienia też tykanie. */
    static void nowyWyglad() {
        Skupienie s = dziala;
        if (s == null) return;
        s.petla.post(() -> {
            if (s.zegar == null || s.tykaJak.equals(Dzwieki.styl(s))) return;
            s.ucisz();
            s.tykaj();
        });
    }

    static boolean dziala() {
        return dziala != null && dziala.alarm == null;
    }

    static void milcz() {
        if (dziala != null && dziala.alarm != null) dziala.stopSelf();
    }

    /** Budzik ściszony do zera milczałby razem z telefonem: na czas alarmu głośniej, potem jak było. */
    private void podglosnij() {
        AudioManager a = getSystemService(AudioManager.class);
        int jest = a.getStreamVolume(AudioManager.STREAM_ALARM), ma = Math.round(a.getStreamMaxVolume(AudioManager.STREAM_ALARM) * .7f);
        if (jest >= ma) return;
        try {
            a.setStreamVolume(AudioManager.STREAM_ALARM, ma, 0);
            glosnosc = jest;
        } catch (SecurityException e) {
            Log.w(ZNAK, "Głośność budzika bez zmian: " + e);
        }
    }

    private void zamilknij() {
        if (glosnosc >= 0) {
            try {
                getSystemService(AudioManager.class).setStreamVolume(AudioManager.STREAM_ALARM, glosnosc, 0);
            } catch (SecurityException e) {
                // zostaje głośniej
            }
            glosnosc = -1;
        }
        if (alarm == null) return;
        try {
            getSystemService(Vibrator.class).cancel();
            alarm.release();
        } catch (Exception e) {
            // już zwolniony
        }
        alarm = null;
    }

    static void przepustka() {
        przepustkaDo = System.currentTimeMillis() + 90000;
    }

    static boolean wglad(Context c) {
        AppOpsManager a = c.getSystemService(AppOpsManager.class);
        return a.checkOpNoThrow(AppOpsManager.OPSTR_GET_USAGE_STATS, Process.myUid(), c.getPackageName()) == AppOpsManager.MODE_ALLOWED;
    }

    static boolean nakladka(Context c) {
        return Settings.canDrawOverlays(c);
    }

    @Override
    public IBinder onBind(Intent i) {
        return null;
    }

    @Override
    public int onStartCommand(Intent i, int flagi, int id) {
        SharedPreferences s = Minutnik.stan(this);
        boolean rozruch = i != null && i.getBooleanExtra(ROZRUCH, false), pelne = s.getBoolean("chceSkupienie", false), tyka = s.getBoolean("tykanie", true) && !rozruch;
        int rodzaj = 0;
        if (Build.VERSION.SDK_INT >= 34) rodzaj = ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE;
        if (Build.VERSION.SDK_INT >= 29 && tyka) rodzaj |= ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK;
        try {
            ServiceCompat.startForeground(this, Minutnik.ID_BIEG, Minutnik.powiadomienie(this), rodzaj);
        } catch (Exception e) {
            Log.w(ZNAK, "Usługa bez zgody systemu: " + e);
            stopSelf();
            return START_NOT_STICKY;
        }
        if (!Minutnik.biegnie(this)) {
            stopSelf();
            return START_NOT_STICKY;
        }
        dziala = this;
        zamilknij();
        czuwaj(s.getLong("koniec", 0) - System.currentTimeMillis());
        if (tyka) tykaj();
        else ucisz();
        petla.removeCallbacksAndMessages(null);
        schowaj();
        wolno.clear();
        if (pelne && s.getBoolean("blokada", true) && wglad(this) && nakladka(this)) {
            zbierzWolno();
            wierzch = getPackageName();
            czytaneDo = System.currentTimeMillis();
        }
        petla.post(this::obchod);
        return START_REDELIVER_INTENT;
    }

    @Override
    public void onDestroy() {
        dziala = null;
        petla.removeCallbacksAndMessages(null);
        schowaj();
        ucisz();
        zamilknij();
        if (czuwanie != null && czuwanie.isHeld()) czuwanie.release();
        ServiceCompat.stopForeground(this, ServiceCompat.STOP_FOREGROUND_REMOVE);
        super.onDestroy();
    }

    /** Bez dokładnych budzików uśpiony telefon spóźniłby się z alarmem, więc na czas minutnika nie zasypia do końca (ekran może być zgaszony). */
    private void czuwaj(long ile) {
        if (czuwanie != null && czuwanie.isHeld()) czuwanie.release();
        czuwanie = null;
        if (!Minutnik.bezZgod(this)) return;
        czuwanie = getSystemService(PowerManager.class).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "prl:minutnik");
        czuwanie.setReferenceCounted(false);
        czuwanie.acquire(ile + Minutnik.ALARM_MS + 5000);
    }

    // ---- tykanie: kilka sekund w pętli odtwarza sam układ dźwięku, więc aplikacja nie musi się budzić
    private void tykaj() {
        String jak = Dzwieki.styl(this);
        if (zegar != null && jak.equals(tykaJak)) return;
        ucisz();
        tykaJak = jak;
        try (InputStream w = getResources().openRawResource(Dzwieki.tykanie(jak))) {
            byte[] b = new byte[w.available()];
            int n = 0;
            for (int r; n < b.length && (r = w.read(b, n, b.length - n)) > 0; ) n += r;
            int ile = (n - 44) & ~1;
            zegar = new AudioTrack.Builder()
                .setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build())
                .setAudioFormat(new AudioFormat.Builder().setEncoding(AudioFormat.ENCODING_PCM_16BIT).setSampleRate(44100).setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build())
                .setTransferMode(AudioTrack.MODE_STATIC)
                .setBufferSizeInBytes(ile)
                .build();
            zegar.write(b, 44, ile);
            zegar.setLoopPoints(0, ile / 2, -1);
            zegar.play();
            Log.i(ZNAK, "tyka jak " + jak);
        } catch (Exception e) {
            Log.w(ZNAK, "Bez tykania: " + e);
            ucisz();
        }
    }

    private void ucisz() {
        if (zegar == null) return;
        try {
            zegar.pause();
            zegar.release();
        } catch (Exception e) {
            // już zwolniony
        }
        zegar = null;
    }

    // ---- blokada innych aplikacji
    private void obchod() {
        if (!Minutnik.biegnie(this)) {
            Minutnik.koniec(this); // budzik systemowy zrobi to samo, tu na wypadek spóźnienia albo braku zgód
            if (alarm == null) stopSelf();
            return;
        }
        long teraz = System.currentTimeMillis();
        int tryb = getSystemService(AudioManager.class).getMode();
        boolean rozmowa = tryb != AudioManager.MODE_NORMAL;
        if (zegar != null) zegar.setVolume(rozmowa ? 0f : 1f);
        if (rozmowa) petla.removeCallbacks(powrot);
        if (!wolno.isEmpty() && getSystemService(PowerManager.class).isInteractive()) {
            czytajWierzch(teraz);
            boolean obca = !rozmowa && teraz > przepustkaDo && !dozwolona(wierzch);
            // zasłona czeka, aż planer naprawdę wróci; przy rozmowie znika od razu
            long ma = rozmowa ? 0 : wierzch.equals(getPackageName()) ? 1800 : 6000;
            if (obca && teraz - zaslonaOd > 3500) zawroc(teraz);
            else if (zaslona != null && !obca && teraz - zaslonaOd > ma) schowaj();
            if (zostalo != null) zostalo.setText(ile());
        }
        if (teraz - tarczaOd >= Zegar.KROK - 500 && getSystemService(PowerManager.class).isInteractive()) {
            tarczaOd = teraz;
            Widzet.odswiezTarcze(this);
        }
        long doKonca = Minutnik.stan(this).getLong("koniec", 0) - System.currentTimeMillis();
        petla.postDelayed(this::obchod, zegar == null && wolno.isEmpty() ? Math.max(20, Math.min(Zegar.KROK, doKonca + 20)) : CO_ILE);
    }

    private void czytajWierzch(long teraz) {
        try {
            UsageEvents z = getSystemService(UsageStatsManager.class).queryEvents(czytaneDo - 1500, teraz);
            UsageEvents.Event e = new UsageEvents.Event();
            while (z != null && z.hasNextEvent()) {
                z.getNextEvent(e);
                if (e.getEventType() == UsageEvents.Event.MOVE_TO_FOREGROUND) wierzch = e.getPackageName();
            }
            czytaneDo = teraz;
        } catch (Exception e) {
            wierzch = getPackageName(); // zgoda cofnięta w trakcie
        }
    }

    private boolean dozwolona(String p) {
        return p == null || p.isEmpty() || wolno.contains(p) || p.contains("incallui") || p.contains("dialer") || p.contains("telecom") || p.contains("emergency") || p.contains("permissioncontroller");
    }

    private void zbierzWolno() {
        wolno.clear();
        wolno.add(getPackageName());
        for (String p : new String[] { "android", "com.android.systemui", "com.android.phone" }) wolno.add(p);
        PackageManager m = getPackageManager();
        for (Intent i : new Intent[] {
            new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME),
            new Intent(Intent.ACTION_DIAL, Uri.parse("tel:")),
            new Intent(AlarmClock.ACTION_SHOW_ALARMS)
        }) for (ResolveInfo r : m.queryIntentActivities(i, PackageManager.MATCH_DEFAULT_ONLY)) wolno.add(r.activityInfo.packageName);
        wolno.remove("com.android.settings"); // zapasowy ekran główny systemu siedzi w ustawieniach
        String tel = getSystemService(TelecomManager.class).getDefaultDialerPackage();
        if (tel != null) wolno.add(tel);
    }

    /** Zasłania obcą aplikację i otwiera planer, dzięki czemu tamta przechodzi w tło i milknie. */
    private void zawroc(long teraz) {
        zaslonaOd = teraz;
        if (zaslona == null) try {
            zaslona = zbudujZaslone();
            WindowManager.LayoutParams p = new WindowManager.LayoutParams(
                WindowManager.LayoutParams.MATCH_PARENT,
                WindowManager.LayoutParams.MATCH_PARENT,
                WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
                WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN | WindowManager.LayoutParams.FLAG_LAYOUT_NO_LIMITS | WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,
                PixelFormat.OPAQUE
            );
            if (Build.VERSION.SDK_INT >= 28) p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getSystemService(WindowManager.class).addView(zaslona, p);
            Log.i(ZNAK, "zasłona dla " + wierzch);
        } catch (Exception e) {
            Log.w(ZNAK, "Bez zasłony: " + e);
            zaslona = null;
            zostalo = null;
        }
        // Najpierw ekran główny, dopiero po chwili planer. Bezpośredni powrót ze strony wiadomości,
        // którą niektóre ekrany główne mają po lewej, zostawiał planer całkiem czarny.
        otworz(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        petla.removeCallbacks(powrot);
        petla.postDelayed(powrot, 900);
    }

    private void otworz(Intent i) {
        try {
            startActivity(i);
        } catch (Exception e) {
            Log.w(ZNAK, "Nie udało się otworzyć: " + e);
        }
    }

    private void schowaj() {
        if (zaslona != null) try {
            getSystemService(WindowManager.class).removeView(zaslona);
        } catch (Exception e) {
            // okna już nie ma
        }
        zaslona = null;
        zostalo = null;
    }

    private String ile() {
        long s = Math.max(0, (Minutnik.stan(this).getLong("koniec", 0) - System.currentTimeMillis()) / 1000);
        return s >= 3600 ? String.format(Locale.ROOT, "%d:%02d:%02d", s / 3600, s / 60 % 60, s % 60) : String.format(Locale.ROOT, "%02d:%02d", s / 60, s % 60);
    }

    private View zbudujZaslone() {
        float g = getResources().getDisplayMetrics().density;
        LinearLayout l = new LinearLayout(this);
        l.setOrientation(LinearLayout.VERTICAL);
        l.setGravity(Gravity.CENTER);
        l.setBackgroundColor(Color.rgb(38, 38, 38));
        l.setPadding(Math.round(32 * g), 0, Math.round(32 * g), 0);
        napis(l, "SKUPIENIE", 30, Color.rgb(241, 235, 221), true, true);
        zostalo = napis(l, ile(), 58, Color.rgb(217, 173, 98), true, true);
        napis(l, Minutnik.stan(this).getString("tytul", ""), 18, Color.rgb(241, 235, 221), false, true);
        napis(l, "Inne aplikacje poczekają do końca. Dzwonić i wyłączyć budzik możesz zawsze.", 14, Color.rgb(185, 173, 154), false, false);
        l.setClickable(true);
        return l;
    }

    private TextView napis(LinearLayout l, String t, int sp, int kolor, boolean gruby, boolean oswald) {
        TextView v = new TextView(this);
        v.setText(t);
        v.setTextSize(sp);
        v.setTextColor(kolor);
        v.setTypeface(Rysownik.kroj(this, oswald, gruby));
        v.setGravity(Gravity.CENTER);
        v.setPadding(0, Math.round(8 * getResources().getDisplayMetrics().density), 0, 0);
        l.addView(v);
        return v;
    }
}
