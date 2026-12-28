package com.martkasobie.prl;

import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.widget.RemoteViews;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Date;
import java.util.List;
import java.util.Locale;
import org.json.JSONArray;
import org.json.JSONObject;

/** Wspólna część widżetów. Dane (całe dni naprzód) zapisuje strona, a „dziś” wylicza sam widżet, więc po północy się zgadza. */
abstract class Widzet extends AppWidgetProvider {

    static final Locale PL = new Locale("pl", "PL");

    abstract RemoteViews narysuj(Context c, JSONObject dane);

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        RemoteViews v = narysuj(c, dane(c));
        for (int id : ids) m.updateAppWidget(id, v);
    }

    static void odswiezWszystkie(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        if (m == null) return;
        for (Widzet w : new Widzet[] { new WidzetMeldunek(), new WidzetJadlospis(), new WidzetDyscyplina() }) {
            int[] ids = m.getAppWidgetIds(new ComponentName(c, w.getClass()));
            if (ids.length > 0) w.onUpdate(c, m, ids);
        }
    }

    static JSONObject dane(Context c) {
        try {
            return new JSONObject(c.getSharedPreferences("widzety", Context.MODE_PRIVATE).getString("dane", "{}"));
        } catch (Exception e) {
            return new JSONObject();
        }
    }

    static String klucz(Date d) {
        return new SimpleDateFormat("yyyy-MM-dd", Locale.ROOT).format(d);
    }

    /** 0 = poniedziałek, tak jak w aplikacji */
    static int dzienTygodnia() {
        return (Calendar.getInstance().get(Calendar.DAY_OF_WEEK) + 5) % 7;
    }

    static String obiad(JSONObject dane, Date d) {
        JSONObject o = dane.optJSONObject("obiady");
        return o == null ? "" : o.optString(klucz(d), "");
    }

    static final class Nawyk {
        String nazwa, godz;
        boolean zrobiony;
    }

    /** Dzisiejsze nawyki według godziny. */
    static List<Nawyk> nawyki(JSONObject dane) {
        List<Nawyk> l = new ArrayList<>();
        JSONArray a = dane.optJSONArray("nawyki");
        JSONObject log = dane.optJSONObject("log");
        JSONArray zrob = log == null ? null : log.optJSONArray(klucz(new Date()));
        for (int i = 0; a != null && i < a.length(); i++) {
            JSONObject n = a.optJSONObject(i);
            JSONArray dni = n == null ? null : n.optJSONArray("dni");
            boolean dzis = false;
            for (int j = 0; dni != null && j < dni.length(); j++) dzis |= dni.optInt(j, -1) == dzienTygodnia();
            if (!dzis) continue;
            Nawyk w = new Nawyk();
            w.nazwa = n.optString("r");
            w.godz = n.optString("g");
            for (int j = 0; zrob != null && j < zrob.length(); j++) w.zrobiony |= n.optString("id").equals(zrob.optString(j));
            l.add(w);
        }
        l.sort((x, y) -> (x.godz.isEmpty() ? "99" : x.godz).compareTo(y.godz.isEmpty() ? "99" : y.godz));
        return l;
    }
}
