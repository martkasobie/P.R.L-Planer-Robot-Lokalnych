package com.martkasobie.prl;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.view.View;
import android.widget.RemoteViews;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import org.json.JSONArray;
import org.json.JSONObject;

/** Kalendarz duży: cały miesiąc. Strzałki przerzucają kartkę, nazwa miesiąca wraca do bieżącego, dzień otwiera się w aplikacji. */
public class WidzetMiesiac extends Kalendarz {

    private static final String AKCJA_KARTKA = "com.martkasobie.prl.KARTKA";
    private static final int WSTECZ = 2, NAPRZOD = 12; // tyle miesięcy wpisów przysyła strona

    @Override
    String nazwa() {
        return "kal3";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = start(dane);
        kartka(t, 0);
        return t;
    }

    private static void kartka(Tresc t, int przesun) {
        t.miesiac = t.dzien.withDayOfMonth(1).plusMonths(przesun);
        t.daj("miesiac", t.miesiac.format(DateTimeFormatter.ofPattern("LLLL yyyy", PL)).toUpperCase(PL));
    }

    private static SharedPreferences pamiec(Context c) {
        return c.getSharedPreferences("kartki", Context.MODE_PRIVATE);
    }

    /** Przerzucona kartka obowiązuje do północy. */
    private static int przesuniecie(Context c, int id) {
        SharedPreferences p = pamiec(c);
        return LocalDate.now().toString().equals(p.getString("dzien", "")) ? p.getInt("w" + id, 0) : 0;
    }

    @Override
    public void onReceive(Context c, Intent i) {
        if (!AKCJA_KARTKA.equals(i.getAction())) {
            super.onReceive(c, i);
            return;
        }
        int id = i.getIntExtra("id", 0), o = i.getIntExtra("o", 0), n = o == 0 ? 0 : przesuniecie(c, id) + o;
        SharedPreferences.Editor e = pamiec(c).edit();
        if (!LocalDate.now().toString().equals(pamiec(c).getString("dzien", ""))) e.clear();
        e.putString("dzien", LocalDate.now().toString()).putInt("w" + id, Math.max(-WSTECZ, Math.min(NAPRZOD, n))).apply();
        onUpdate(c, AppWidgetManager.getInstance(c), new int[] { id });
    }

    @Override
    void przygotuj(Context c, int id, Tresc t) {
        kartka(t, przesuniecie(c, id));
    }

    @Override
    void dotyk(Context c, RemoteViews v, int id, JSONObject o, Tresc t, float s) {
        float w = (float) o.optDouble("w"), h = (float) o.optDouble("h");
        JSONArray p = o.optJSONArray("pasek"), d = o.optJSONArray("dni");
        prostokat(v, R.id.ramka_pasek, p, w, h, s);
        prostokat(v, R.id.ramka_dni, d, w, h, s);
        int[] pas = { R.id.wstecz, R.id.miesiac, R.id.naprzod };
        for (int i = 0; i < 3; i++) {
            Intent q = new Intent(c, WidzetMiesiac.class).setAction(AKCJA_KARTKA).putExtra("id", id).putExtra("o", i - 1);
            v.setOnClickPendingIntent(pas[i], PendingIntent.getBroadcast(c, id * 3 + i, q, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        }
        int[] rzedy = { R.id.rzad1, R.id.rzad2, R.id.rzad3, R.id.rzad4, R.id.rzad5, R.id.rzad6 };
        int ile = rzedy(t.miesiac), puste = t.miesiac.getDayOfWeek().getValue() - 1;
        for (int i = 0; i < 6; i++) v.setViewVisibility(rzedy[i], i < ile ? View.VISIBLE : View.GONE);
        for (int i = 0; i < ile * 7; i++) v.setOnClickPendingIntent(KOMORKI[i], Minutnik.otworz(c, "dzien-" + t.miesiac.plusDays(i - puste)));
    }

    private static final int[] KOMORKI = {
        R.id.d0, R.id.d1, R.id.d2, R.id.d3, R.id.d4, R.id.d5, R.id.d6,
        R.id.d7, R.id.d8, R.id.d9, R.id.d10, R.id.d11, R.id.d12, R.id.d13,
        R.id.d14, R.id.d15, R.id.d16, R.id.d17, R.id.d18, R.id.d19, R.id.d20,
        R.id.d21, R.id.d22, R.id.d23, R.id.d24, R.id.d25, R.id.d26, R.id.d27,
        R.id.d28, R.id.d29, R.id.d30, R.id.d31, R.id.d32, R.id.d33, R.id.d34,
        R.id.d35, R.id.d36, R.id.d37, R.id.d38, R.id.d39, R.id.d40, R.id.d41
    };
}
