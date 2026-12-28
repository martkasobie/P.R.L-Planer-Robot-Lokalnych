package com.martkasobie.prl;

import android.content.Context;
import android.graphics.Paint;
import android.graphics.Rect;
import android.os.SystemClock;
import android.util.TypedValue;
import android.widget.RemoteViews;
import org.json.JSONObject;

/**
 * Tykające cyfry na bębenkach. Odlicza sam system (Chronometer), więc aplikacja nie musi działać.
 * Są dwa zegary, jeden na drugim: ciemny widać tylko nad jasnymi bębenkami, jasny tylko nad czerwonymi.
 */
final class Zegar {

    private Zegar() {}

    static void ustaw(Context c, RemoteViews v, JSONObject o, int ile, float s, float szer) {
        float[] u = Rysownik.uklad(c, o.optJSONArray("beb"), ile);
        float fs = u[5] * s, luz = (u[3] - .6f * u[5]) / 2;
        Paint p = new Paint();
        p.setTypeface(Rysownik.kroj(c, false, true));
        p.setTextSize(fs);
        Rect bez = new Rect(), z = new Rect();
        p.getTextBounds("0", 0, 1, bez);
        p.setLetterSpacing(Rysownik.ROZSTAW);
        p.getTextBounds("0", 0, 1, z);
        // odstęp między literami bywa dodawany za znakiem albo po połowie z obu stron; mierzymy, jak robi to ten telefon
        float przed = z.left - bez.left, za = Rysownik.ROZSTAW * fs - przed;
        float gora = u[6] * s + p.getFontMetrics().ascent, dol = (float) o.optDouble("h") * s - gora - 3 * fs;
        float srodek = u[0] + (ile - 2) * u[2] - 1; // granica jasnych i czerwonych
        Widzet.odsun(v, R.id.ramka_minuty, (u[0] + luz) * s - przed, gora, (szer - srodek) * s, dol);
        Widzet.odsun(v, R.id.ramka_sekundy, srodek * s, gora, (szer - (u[0] + ile * u[2] - 2 - luz)) * s - za, dol);
        long baza = SystemClock.elapsedRealtime() + Minutnik.stan(c).getLong("koniec", 0) - System.currentTimeMillis();
        for (int id : new int[] { R.id.minuty, R.id.sekundy }) {
            v.setTextViewTextSize(id, TypedValue.COMPLEX_UNIT_PX, fs);
            v.setChronometerCountDown(id, true);
            v.setChronometer(id, baza, null, true);
        }
    }

    static void zatrzymaj(RemoteViews v) {
        for (int id : new int[] { R.id.minuty, R.id.sekundy }) v.setChronometer(id, SystemClock.elapsedRealtime(), null, false);
    }
}
