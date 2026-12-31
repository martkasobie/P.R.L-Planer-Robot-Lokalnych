package com.martkasobie.prl;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.graphics.Bitmap;
import android.os.Bundle;
import android.view.View;
import android.widget.RemoteViews;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Date;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import org.json.JSONArray;
import org.json.JSONObject;

/** Wspólna część widżetów. Dane (całe dni naprzód) zapisuje strona, a „dziś” wylicza sam widżet, więc po północy się zgadza. */
abstract class Widzet extends AppWidgetProvider {

    static final Locale PL = new Locale("pl", "PL");
    static final String[] DNI = { "PN", "WT", "ŚR", "CZ", "PT", "SB", "ND" };
    private static final String[] DNI_DL = { "PON.", "WT.", "ŚR.", "CZW.", "PT.", "SOB.", "NIEDZ." };
    private static final String[] RZYM = { "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII" };

    /** Co namalować: napisy według oznaczeń z opisu, cyfry na bębenkach i czy na nich ma tykać zegar. */
    static final class Tresc {

        final Map<String, Rysownik.Napis> napisy = new HashMap<>();
        /** cyfry malowane na stałe; tyka: odlicza je ekran główny; zegar: pokazuje w ich miejscu godzinę */
        String klucz, cyfry;
        boolean tyka, zegar, dluga;
        final boolean[] skasowane = new boolean[2];
        /** ile minut zostało (podziałki) i godzina najbliższego nawyku (budzik), -1 gdy go nie ma */
        float minuty;
        int zrobione, ile;
        float alarm = -1;
        final List<float[]> punkty = new ArrayList<>();
        android.text.TextPaint licznik;
        // kalendarz
        JSONObject dane;
        java.time.LocalDate dzien, miesiac;

        void daj(String id, String t) {
            napisy.put(id, new Rysownik.Napis(t, false));
        }

        void daj(String id, String t, boolean zrobione) {
            napisy.put(id, new Rysownik.Napis(t, zrobione));
        }
    }

    /** nazwa w danych ze strony: meldunek, dyscyplina */
    abstract String nazwa();

    /** dokąd prowadzi dotknięcie */
    abstract String cel();

    abstract Tresc tresc(Context c, String styl, JSONObject dane);

    String styl(JSONObject dane) {
        JSONObject style = dane.optJSONObject("style");
        return style == null ? "maszynopis" : style.optString(nazwa(), "maszynopis");
    }

    /** Dla widżetu, który pamięta coś swojego (przerzucona kartka kalendarza). */
    void przygotuj(Context c, int id, Tresc t) {}

    /** Dodatkowe pola dotyku. */
    void dotyk(Context c, RemoteViews v, int id, JSONObject o, Tresc t, float s) {}

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        JSONObject dane = dane(c);
        String styl = styl(dane);
        Tresc t = tresc(c, styl, dane);
        for (int id : ids) {
            przygotuj(c, id, t);
            m.updateAppWidget(id, widok(c, m, id, styl, t));
        }
        Zegar.nastepnaZmiana(c, styl, t);
    }

    @Override
    public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle o) {
        onUpdate(c, m, new int[] { id });
    }

    private RemoteViews widok(Context c, AppWidgetManager m, int id, String styl, Tresc t) {
        JSONObject o = Rysownik.opis(c, styl, t.klucz);
        float w = (float) o.optDouble("w"), h = (float) o.optDouble("h"), g = c.getResources().getDisplayMetrics().density;
        // w pionie widżet ma szerokość minimalną i wysokość maksymalną z podanych przez ekran główny
        Bundle op = m.getAppWidgetOptions(id);
        int dw = op.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH), dh = op.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT);
        float s = dw > 0 && dh > 0 ? Math.min(dw / w, dh / h) : 1;
        s = Math.max(.4f, Math.min(s, 1.6f)) * g;
        RemoteViews v = new RemoteViews(c.getPackageName(), uklad(styl, t.klucz));
        v.setImageViewBitmap(R.id.obraz, Rysownik.maluj(c, styl, t, s, false));
        v.setOnClickPendingIntent(R.id.tlo, Minutnik.otworz(c, cel()));
        JSONArray plus = o.optJSONArray("plus");
        v.setViewVisibility(R.id.ramka_dodaj, plus == null ? View.GONE : View.VISIBLE);
        if (plus != null) {
            // pole dotyku trochę większe niż rysunek przycisku
            float x = (float) plus.optDouble(0) - 8, y = (float) plus.optDouble(1) - 8;
            odsun(v, R.id.ramka_dodaj, x * s, y * s, (w - x - (float) plus.optDouble(2) - 16) * s, (h - y - (float) plus.optDouble(3) - 16) * s);
            PendingIntent p = Minutnik.otworz(c, "zadanie");
            v.setOnClickPendingIntent(R.id.dodaj, p);
        }
        for (String k : new String[] { "start", "stop" }) if (o.has(k)) {
            boolean start = "start".equals(k);
            prostokat(v, start ? R.id.ramka_start : R.id.ramka_stop, o.optJSONArray(k), w, h, s);
            v.setOnClickPendingIntent(start ? R.id.start : R.id.stop, Minutnik.otworz(c, k));
        }
        JSONObject ta = o.optJSONObject("tarcza");
        if (ta != null) {
            float r = (float) ta.optDouble("R"), x = (float) ta.optDouble("cx") - r, y = (float) ta.optDouble("cy") - r;
            odsun(v, R.id.ramka_tarcza, x * s, y * s, (w - x - 2 * r) * s, (h - y - 2 * r) * s);
        }
        dotyk(c, v, id, o, t, s);
        if (o.has("cyf")) {
            Zegar.cyfry(c, v, o, t, s);
            return v;
        }
        boolean bebny = t.tyka && o.has("beb");
        v.setViewVisibility(R.id.ramka_minuty, bebny ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.ramka_sekundy, bebny ? View.VISIBLE : View.GONE);
        if (bebny) Zegar.ustaw(c, v, o, t.cyfry.length(), s, w);
        else if (o.has("beb")) Zegar.zatrzymaj(v);
        return v;
    }

    /** Wskazówki i blask cyfr da się podać tylko w układzie, dlatego kilka wyglądów ma własny. */
    private static int uklad(String styl, String klucz) {
        if ("kwity".equals(styl) && !"m".equals(klucz)) return R.layout.widzet_okienko; // pasek biletów
        switch (styl) {
            case "b2": return R.layout.widzet_b2;
            case "b5": return R.layout.widzet_b5;
            case "k2":
            case "k4": return R.layout.widzet_okienko;
            case "n2": return R.layout.widzet_n2;
            case "d3": return R.layout.widzet_d3;
            case "kal3": return R.layout.widzet_miesiac;
            default: return Rysownik.maszynowa() ? R.layout.widzet : R.layout.widzet_prosty;
        }
    }

    static void prostokat(RemoteViews v, int id, JSONArray q, float w, float h, float s) {
        float x = (float) q.optDouble(0), y = (float) q.optDouble(1);
        odsun(v, id, x * s, y * s, (w - x - (float) q.optDouble(2)) * s, (h - y - (float) q.optDouble(3)) * s);
    }

    static void odsun(RemoteViews v, int id, float l, float g, float p, float d) {
        v.setViewPadding(id, Math.max(0, Math.round(l)), Math.max(0, Math.round(g)), Math.max(0, Math.round(p)), Math.max(0, Math.round(d)));
    }

    static Widzet[] wszystkie() {
        return new Widzet[] { new WidzetMeldunek(), new WidzetDyscyplina(), new WidzetDzis(), new WidzetDni(), new WidzetMiesiac() };
    }

    static Widzet ktory(String nazwa) {
        for (Widzet w : wszystkie()) if (w.nazwa().equals(nazwa)) return w;
        return new WidzetMeldunek();
    }

    /** Sama Dyscyplina: podziałka jajka i minutnika stołowego przesuwa się razem z czasem. */
    static void odswiezTarcze(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        int[] ids = m == null ? new int[0] : m.getAppWidgetIds(new ComponentName(c, WidzetDyscyplina.class));
        if (ids.length > 0) new WidzetDyscyplina().onUpdate(c, m, ids);
    }

    static void odswiezWszystkie(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        if (m == null) return;
        for (Widzet w : wszystkie()) {
            int[] ids = m.getAppWidgetIds(new ComponentName(c, w.getClass()));
            if (ids.length > 0) w.onUpdate(c, m, ids);
        }
    }

    /** Obrazek do wyboru wyglądu w aplikacji: ten sam rysunek i te same dane co na ekranie głównym. */
    static Bitmap podglad(Context c, String ktory, String styl) {
        Tresc t = ktory(ktory).tresc(c, styl, dane(c));
        if (t.tyka) t.cyfry = t.dluga ? "1:25:00" : "25:00";
        if (t.zegar) t.cyfry = new SimpleDateFormat("H:mm", Locale.ROOT).format(new Date());
        return Rysownik.maluj(c, styl, t, 2.5f, true);
    }

    /** Nawyk zaliczony przez minutnik przy zamkniętej aplikacji: widżet ma to wiedzieć od razu. */
    static void zaliczony(Context c, String id) {
        if (id == null || id.isEmpty()) return;
        try {
            JSONObject d = dane(c), log = d.optJSONObject("log");
            if (log == null) d.put("log", log = new JSONObject());
            JSONArray l = log.optJSONArray(klucz(new Date()));
            if (l == null) log.put(klucz(new Date()), l = new JSONArray());
            for (int i = 0; i < l.length(); i++) if (id.equals(l.optString(i))) return;
            l.put(id);
            c.getSharedPreferences("widzety", Context.MODE_PRIVATE).edit().putString("dane", d.toString()).apply();
        } catch (Exception e) {
            // poprawi to strona przy najbliższym otwarciu
        }
    }

    static JSONObject dane(Context c) {
        try {
            return new JSONObject(c.getSharedPreferences("widzety", Context.MODE_PRIVATE).getString("dane", "{}"));
        } catch (Exception e) {
            return new JSONObject();
        }
    }

    // ---- daty
    static String klucz(Date d) {
        return new SimpleDateFormat("yyyy-MM-dd", Locale.ROOT).format(d);
    }

    /** 0 = poniedziałek, tak jak w aplikacji */
    static int dzienTygodnia() {
        return (Calendar.getInstance().get(Calendar.DAY_OF_WEEK) + 5) % 7;
    }

    static int tydzien() {
        return java.time.LocalDate.now().get(java.time.temporal.IsoFields.WEEK_OF_WEEK_BASED_YEAR);
    }

    /** „PON. 28 GRUDNIA” */
    static String dzienMiesiac() {
        return DNI_DL[dzienTygodnia()] + " " + new SimpleDateFormat("d MMMM", PL).format(new Date()).toUpperCase(PL);
    }

    /** „28 XII” albo „28.XII.26” */
    static String rzymska(boolean zRokiem) {
        Calendar k = Calendar.getInstance();
        int d = k.get(Calendar.DAY_OF_MONTH);
        String m = RZYM[k.get(Calendar.MONTH)];
        return zRokiem ? String.format(Locale.ROOT, "%d.%s.%02d", d, m, k.get(Calendar.YEAR) % 100) : d + " " + m;
    }

    static String obiad(JSONObject dane, Date d) {
        JSONObject o = dane.optJSONObject("obiady");
        return o == null ? "" : o.optString(klucz(d), "");
    }

    // ---- nawyki
    static final class Nawyk {

        String nazwa, godz;
        int min;
        boolean zrobiony;

        String zGodzina() {
            return godz.isEmpty() ? nazwa : godz + " " + nazwa;
        }

        /** 21:30 to 21,5 */
        float oKtorej() {
            String[] g = godz.split(":");
            try {
                return Integer.parseInt(g[0]) + Integer.parseInt(g[1]) / 60f;
            } catch (RuntimeException e) {
                return 0;
            }
        }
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
            w.min = n.optInt("c", 0);
            for (int j = 0; zrob != null && j < zrob.length(); j++) w.zrobiony |= n.optString("id").equals(zrob.optString(j));
            l.add(w);
        }
        l.sort((x, y) -> (x.godz.isEmpty() ? "99" : x.godz).compareTo(y.godz.isEmpty() ? "99" : y.godz));
        return l;
    }

    static int zrobione(List<Nawyk> l) {
        int z = 0;
        for (Nawyk n : l) if (n.zrobiony) z++;
        return z;
    }
}
