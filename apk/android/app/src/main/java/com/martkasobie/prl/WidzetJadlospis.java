package com.martkasobie.prl;

import android.content.Context;
import java.util.Calendar;
import org.json.JSONObject;

/** „Jadłospis” na ten tydzień, z wyróżnionym dzisiejszym dniem. */
public class WidzetJadlospis extends Widzet {

    private static final int SZEROKO = 29; // znaków w wierszu maszynopisu, bez nazwy dnia

    @Override
    String nazwa() {
        return "jadlospis";
    }

    @Override
    String cel() {
        return "kuchnia";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = new Tresc();
        int dzis = dzienTygodnia();
        t.klucz = "j" + dzis;
        String nr = String.valueOf(tydzien());
        t.daj("tydz", "kwity".equals(styl) ? "jadłospis tygodnia " + nr : "szuflada".equals(styl) ? "JADŁOSPIS • TYDZ. " + nr : "tydz. " + nr);
        Calendar k = Calendar.getInstance();
        k.add(Calendar.DAY_OF_MONTH, -dzis);
        for (int i = 0; i < 7; i++) {
            String o = obiad(dane, k.getTime());
            if (o.isEmpty()) o = "–";
            t.daj("d" + i, "maszynopis".equals(styl) ? kropki(DNI[i].toLowerCase(PL), WidzetMeldunek.male(o)) : o);
            k.add(Calendar.DAY_OF_MONTH, 1);
        }
        return t;
    }

    private static String kropki(String dzien, String o) {
        if (o.length() > SZEROKO - 3) o = o.substring(0, SZEROKO - 4) + "…";
        StringBuilder s = new StringBuilder(dzien).append(' ');
        for (int i = o.length(); i < SZEROKO; i++) s.append('.');
        return s.append(' ').append(o).toString();
    }
}
