package com.martkasobie.prl;

import android.content.Context;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import org.json.JSONArray;
import org.json.JSONObject;

/** Wspólna część trzech widżetów kalendarza: wydzieranka z porą roku, wpisy i święta ze strony. */
abstract class Kalendarz extends Widzet {

    private static final String[] SKROT = { "pn", "wt", "śr", "cz", "pt", "sb", "nd" };

    static final class Wpis {

        final String tekst;
        final boolean swieto, wolne;

        Wpis(String tekst, boolean swieto, boolean wolne) {
            this.tekst = tekst;
            this.swieto = swieto;
            this.wolne = wolne;
        }
    }

    @Override
    String cel() {
        return "kalendarz";
    }

    /** Kalendarz ma jeden wygląd, zmienia się tylko obrazek. */
    @Override
    String styl(JSONObject dane) {
        return nazwa();
    }

    /** zima XII-II, wiosna III-V, lato VI-VIII, jesień IX-XI, tak jak w aplikacji */
    static String pora(LocalDate d) {
        return new String[] { "zima", "wiosna", "lato", "jesien" }[d.getMonthValue() % 12 / 3];
    }

    static Tresc start(JSONObject dane) {
        Tresc t = new Tresc();
        t.dane = dane;
        t.dzien = LocalDate.now();
        t.klucz = pora(t.dzien);
        t.daj("dzien", t.dzien.format(DateTimeFormatter.ofPattern("EEEE", PL)));
        return t;
    }

    static int rzedy(LocalDate pierwszy) {
        return (pierwszy.getDayOfWeek().getValue() - 1 + pierwszy.lengthOfMonth() + 6) / 7;
    }

    /** Najpierw święta, potem własne wpisy. Niedziele handlowe są tylko na kartce miesiąca. */
    static List<Wpis> wpisy(JSONObject dane, LocalDate d, boolean zHandlowymi) {
        List<Wpis> l = new ArrayList<>();
        JSONObject s = dane.optJSONObject("swieta"), w = dane.optJSONObject("wpisy");
        JSONArray a = s == null ? null : s.optJSONArray(d.toString()), b = w == null ? null : w.optJSONArray(d.toString());
        for (int i = 0; a != null && i < a.length(); i++) {
            JSONArray q = a.optJSONArray(i);
            if (q != null && (zHandlowymi || q.optInt(2) == 0)) l.add(new Wpis(q.optString(0), true, q.optInt(1) == 1));
        }
        for (int i = 0; b != null && i < b.length(); i++) l.add(new Wpis(b.optString(i), false, false));
        return l;
    }

    static String kiedy(LocalDate d, LocalDate dzis) {
        return d.equals(dzis) ? "dziś" : d.equals(dzis.plusDays(1)) ? "jutro" : SKROT[d.getDayOfWeek().getValue() - 1] + " " + d.getDayOfMonth();
    }

    static String wezwania(int n) {
        int j = n % 10, d = n % 100;
        return n == 0 ? "brak wezwań" : n == 1 ? "1 wezwanie" : n + (j > 1 && j < 5 && (d < 12 || d > 14) ? " wezwania" : " wezwań");
    }

    /** Wschód i zachód w Warszawie, ten sam wzór co na stronie. */
    static String[] slonce(LocalDate d) {
        double r = Math.PI / 180, lat = 52.23, lon = 21.01, g = 2 * Math.PI / 365 * (d.getDayOfYear() - .5);
        double eq = 229.18 * (.000075 + .001868 * Math.cos(g) - .032077 * Math.sin(g) - .014615 * Math.cos(2 * g) - .040849 * Math.sin(2 * g));
        double de = .006918 - .399912 * Math.cos(g) + .070257 * Math.sin(g) - .006758 * Math.cos(2 * g) + .000907 * Math.sin(2 * g) - .002697 * Math.cos(3 * g) + .00148 * Math.sin(3 * g);
        double ha = Math.acos(Math.cos(90.833 * r) / (Math.cos(lat * r) * Math.cos(de)) - Math.tan(lat * r) * Math.tan(de)) / r;
        double off = d.atTime(12, 0).atZone(ZoneId.systemDefault()).getOffset().getTotalSeconds() / 60.0;
        return new String[] { godzina(720 - 4 * (lon + ha) - eq + off), godzina(720 - 4 * (lon - ha) - eq + off) };
    }

    private static String godzina(double min) {
        int m = (int) Math.round(min);
        return String.format(Locale.ROOT, "%d:%02d", m / 60, m % 60);
    }
}
