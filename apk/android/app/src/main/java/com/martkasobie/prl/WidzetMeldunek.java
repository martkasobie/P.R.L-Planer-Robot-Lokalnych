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
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = new Tresc();
        t.klucz = "m";
        boolean tablica = "d3".equals(styl), telewizor = "d4b".equals(styl);
        boolean masz = "maszynopis".equals(styl), kwit = "kwity".equals(styl);
        t.daj("data", masz ? rzymska(true) : kwit ? rzymska(false) : dzienMiesiac());
        t.daj("numer", String.format(Locale.ROOT, kwit ? "№ %04d" : "№ %06d", Calendar.getInstance().get(Calendar.DAY_OF_YEAR)));
        t.daj("po1", DNI[(dzienTygodnia() + 1) % 7]);
        t.daj("po2", DNI[(dzienTygodnia() + 2) % 7]);
        JSONArray z = dane.optJSONArray("zadania");
        int jest = z == null ? 0 : z.length(), ile = Math.max(jest, dane.optInt("ile", jest));
        for (int i = 0; i < 3 && i < jest; i++) {
            String s = z.optString(i);
            t.daj("z" + (i + 1), masz ? (i + 1) + ". " + male(s) : s);
        }
        if (jest == 0) t.daj("z1", "\u0001" + (masz ? "kolejka pusta. Czysto!" : "Kolejka pusta. Czysto!")); // bez kratki
        if (ile > 3) t.daj("wiecej", masz ? "4. i jeszcze " + (ile - 3) + " ..." : "i jeszcze " + (ile - 3) + (kwit ? sprawy(ile - 3) : ""));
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
            t.daj("dataK", new String[] { "pn.", "wt.", "śr.", "czw.", "pt.", "sob.", "ndz." }[dzienTygodnia()] + " " + rzymska(false).replace(' ', '.'));
        }
        t.daj("obiad", (kwit || tablica || telewizor ? "" : "obiad: ") + (o.isEmpty() ? "nie wpisano" : masz ? male(o) : o));
        List<Nawyk> n = nawyki(dane);
        String stan = zrobione(n) + (masz ? "/" : " z ") + n.size();
        if (!n.isEmpty()) t.daj("nawyki", masz ? "nawyki: " + stan : "szuflada".equals(styl) ? "nawyki " + stan : stan);
        else if (kwit) t.daj("nawyki", "brak");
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

    static String male(String s) {
        return s.isEmpty() ? s : s.substring(0, 1).toLowerCase(PL) + s.substring(1);
    }
}
