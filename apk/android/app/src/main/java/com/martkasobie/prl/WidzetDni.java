package com.martkasobie.prl;

import android.content.Context;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import org.json.JSONObject;

/** Kalendarz średni: obrazek, data i trzy najbliższe wpisy albo święta. */
public class WidzetDni extends Kalendarz {

    @Override
    String nazwa() {
        return "kal2";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = start(dane);
        t.daj("miesiac", t.dzien.format(DateTimeFormatter.ofPattern("LLLL yyyy", PL)));
        int n = 0;
        for (int i = 0; i < 120 && n < 3; i++) {
            LocalDate d = t.dzien.plusDays(i);
            for (Wpis w : wpisy(dane, d, false)) {
                if (n == 3) break;
                n++;
                t.daj("k" + n, kiedy(d, t.dzien));
                t.daj("w" + n, (w.swieto ? "\u0002" : "") + w.tekst);
            }
        }
        String[] s = slonce(t.dzien);
        t.daj("wschod", s[0]);
        t.daj("zachod", s[1]);
        return t;
    }
}
