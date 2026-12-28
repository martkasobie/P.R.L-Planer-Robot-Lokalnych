package com.martkasobie.prl;

import android.content.Context;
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
        float[] u = Rysownik.uklad(o.optJSONArray("beb"), ile);
        float fs = u[5] * s, luz = (u[3] - u[2]) / 2; // cyfra jest o włos szersza od bębenka, więc wychodzi po równo w obie strony
        float gora = u[6] * s + Rysownik.pismoZegara(fs).getFontMetrics().ascent, dol = (float) o.optDouble("h") * s - gora - 1.5f * fs;
        float srodek = u[0] + (ile - 2) * u[2] - .75f; // granica jasnych i czerwonych
        Widzet.odsun(v, R.id.ramka_minuty, (u[0] + luz) * s, gora, (szer - srodek) * s, dol);
        Widzet.odsun(v, R.id.ramka_sekundy, srodek * s, gora, (szer - (u[0] + ile * u[2] + luz)) * s, dol);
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
