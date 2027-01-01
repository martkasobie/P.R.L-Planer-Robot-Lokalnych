package com.martkasobie.prl;

import android.content.Context;
import org.json.JSONObject;

/** Minutnik tyka i dzwoni jak urządzenie z wybranego widżetu Dyscypliny: jajko, minutnik stołowy, zegarek, radiobudzik albo cyfry. */
final class Dzwieki {

    private Dzwieki() {}

    static String styl(Context c) {
        JSONObject dane;
        try {
            dane = new JSONObject(c.getSharedPreferences("widzety", Context.MODE_PRIVATE).getString("dane", "{}"));
        } catch (Exception e) {
            dane = new JSONObject();
        }
        return new WidzetDyscyplina().styl(dane);
    }

    static int tykanie(String styl) {
        switch (styl) {
            case "k2": return R.raw.tyk_k2;
            case "k4": return R.raw.tyk_k4;
            case "b2": return R.raw.tyk_b2;
            case "b5": return R.raw.tyk_b5;
            default: return R.raw.tyk_n2;
        }
    }

    static int alarm(String styl) {
        switch (styl) {
            case "k2": return R.raw.alarm_k2;
            case "k4": return R.raw.alarm_k4;
            case "b2": return R.raw.alarm_b2;
            case "b5": return R.raw.alarm_b5;
            default: return R.raw.alarm_n2;
        }
    }
}
