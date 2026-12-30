package com.martkasobie.prl;

import android.content.Context;
import java.util.List;
import org.json.JSONObject;

/** Kalendarz mały: obrazek, liczba dnia i dzisiejsze wezwania. */
public class WidzetDzis extends Kalendarz {

    @Override
    String nazwa() {
        return "kal1";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = start(dane);
        List<Wpis> l = wpisy(dane, t.dzien, false);
        int ile = 0;
        String pierwszy = "";
        for (Wpis w : l) if (!w.swieto && ile++ == 0) pierwszy = w.tekst;
        if (ile == 0 && !l.isEmpty()) pierwszy = l.get(0).tekst;
        t.daj("ile", wezwania(ile));
        t.daj("pierwsze", pierwszy);
        return t;
    }
}
