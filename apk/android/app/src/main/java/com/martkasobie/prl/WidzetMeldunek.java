package com.martkasobie.prl;

import android.content.Context;
import java.util.Calendar;
import java.util.Date;
import java.util.List;
import java.util.Locale;
import org.json.JSONArray;
import org.json.JSONObject;

/** „Meldunek dnia”: zadania z czynu społecznego, dzisiejszy obiad i stan nawyków. */
public class WidzetMeldunek extends Widzet {

    @Override
    String nazwa() {
        return "meldunek";
    }

    @Override
    String cel() {
        return "dzis";
    }

    @Override
    String domyslny() {
        return "kwity";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = new Tresc();
        t.klucz = "m";
        boolean tablica = "d3".equals(styl), telewizor = "d4b".equals(styl);
        t.daj("data", rzymska());
        t.daj("numer", String.format(Locale.ROOT, "№ %04d", Calendar.getInstance().get(Calendar.DAY_OF_YEAR)));
        JSONArray z = dane.optJSONArray("zadania");
        int jest = z == null ? 0 : z.length(), ile = Math.max(jest, dane.optInt("ile", jest));
        for (int i = 0; i < 3 && i < jest; i++) {
            t.daj("z" + (i + 1), z.optString(i));
        }
        if (jest == 0) t.daj("z1", "Kolejka pusta. Czysto!");
        if (ile > 3) t.daj("wiecej", "i jeszcze " + (ile - 3) + (telewizor ? "" : sprawy(ile - 3)));
        String o = obiad(dane, new Date());
        if (tablica) {
            t.daj("dzien", new java.text.SimpleDateFormat("EEEE d MMMM", PL).format(new Date()));
            if (jest == 0) {
                t.daj("z1", "Kolejka pusta");
                t.daj("z2", "Czysto!");
            }
            for (int i = 1; i <= 3 && i <= jest; i++) t.daj("nr" + i, String.valueOf(i));
            if (ile > 3) t.daj("opoz", "opóźnione: jeszcze " + (ile - 3));
        } else if (telewizor) {
            if (jest == 0) t.klucz = "mp"; // plansza kontrolna z napisem „Kolejka pusta”
            t.daj("dataK", new String[] { "pn.", "wt.", "śr.", "czw.", "pt.", "sob.", "ndz." }[dzienTygodnia()] + " " + rzymska().replace(' ', '.'));
        }
        t.daj("obiad", o.isEmpty() ? "nie wpisano" : o);
        List<Nawyk> n = nawyki(dane);
        String stan = zrobione(n) + " z " + n.size();
        t.daj("nawyki", n.isEmpty() ? "brak" : stan);
        t.daj("licznik", n.isEmpty() ? "brak" : stan);
        t.ile = n.size();
        t.zrobione = zrobione(n);
        if (tablica) {
            t.licznik = new android.text.TextPaint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            t.licznik.setTypeface(Rysownik.kroj(c, true, true));
        }
        return t;
    }

    /** 1 sprawa, 2 sprawy, 5 spraw, 22 sprawy */
    private static String sprawy(int n) {
        int d = n % 10, s = n % 100;
        return n == 1 ? " sprawa" : d >= 2 && d <= 4 && (s < 12 || s > 14) ? " sprawy" : " spraw";
    }
}
