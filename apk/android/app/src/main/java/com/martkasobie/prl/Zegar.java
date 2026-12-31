package com.martkasobie.prl;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.graphics.Paint;
import android.os.Build;
import android.os.SystemClock;
import android.util.TypedValue;
import android.view.View;
import android.widget.RemoteViews;
import org.json.JSONObject;

/** Tykające cyfry. Odlicza sam system (Chronometer), więc aplikacja nie musi działać. */
final class Zegar {

    private Zegar() {}

    /** Zwykłe okienko cyfr: odlicza minutnik albo stoi w nim godzina, jedno i drugie zmienia sam ekran główny. */
    static void cyfry(Context c, RemoteViews v, JSONObject o, Widzet.Tresc t, float s) {
        JSONObject cf = o.optJSONObject("cyf");
        Paint p = Rysownik.pismoCyfr(cf, t.dluga ? 7 : 5, s);
        float x = (float) cf.optDouble("x"), sz = (float) cf.optDouble("w"), gora = (float) cf.optDouble("y") * s + p.getFontMetrics().ascent;
        // po bokach zapas, żeby szersza czcionka systemu nie została obcięta
        Widzet.odsun(v, R.id.ramka_cyfry, (x - 6) * s, gora, ((float) o.optDouble("w") - x - sz - 6) * s, (float) o.optDouble("h") * s - gora - 1.5f * p.getTextSize());
        for (int id : new int[] { R.id.odlicza, R.id.godzina }) {
            v.setTextViewTextSize(id, TypedValue.COMPLEX_UNIT_PX, p.getTextSize());
            v.setTextColor(id, Rysownik.kolor(cf.optString("k")));
        }
        v.setViewVisibility(R.id.odlicza, t.tyka ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.godzina, t.zegar ? View.VISIBLE : View.GONE);
        long teraz = SystemClock.elapsedRealtime();
        v.setChronometerCountDown(R.id.odlicza, true);
        v.setChronometer(R.id.odlicza, t.tyka ? teraz + Minutnik.stan(c).getLong("koniec", 0) - System.currentTimeMillis() : teraz, null, t.tyka);
    }

    static final long KROK = 15000;

    /**
     * Podziałka z minutami i skala radia same się nie ruszą: przesuwamy je co 15 sekund albo co 10 minut,
     * ale tylko gdy telefon i tak nie śpi. Gdy działa usługa minutnika, podziałkę przesuwa ona.
     * Po północy zmienia się data i obrazek pory roku.
     */
    static void nastepnaZmiana(Context c, String styl, Widzet.Tresc t) {
        long teraz = System.currentTimeMillis();
        if (t.tyka && ("k2".equals(styl) || "k4".equals(styl))) {
            if (!Skupienie.dziala()) obudz(c, 4, teraz + KROK);
        } else if ("b2".equals(styl)) obudz(c, 4, teraz + 600000);
        obudz(c, 5, java.time.LocalDate.now().plusDays(1).atStartOfDay(java.time.ZoneId.systemDefault()).toInstant().toEpochMilli() + 1500);
    }

    private static void obudz(Context c, int kod, long kiedy) {
        AlarmManager a = c.getSystemService(AlarmManager.class);
        PendingIntent p = PendingIntent.getBroadcast(c, kod, new Intent(c, Zdarzenia.class).setAction(kod == 4 ? Minutnik.AKCJA_TARCZA : Minutnik.AKCJA_ODSWIEZ), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        if (kiedy <= System.currentTimeMillis()) return;
        if (Build.VERSION.SDK_INT < 31 || a.canScheduleExactAlarms()) a.setExact(AlarmManager.RTC, kiedy, p);
        else a.set(AlarmManager.RTC, kiedy, p);
    }
}
