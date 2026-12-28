package com.martkasobie.prl;

import android.content.Context;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import org.json.JSONObject;

/** Na bębenkach odlicza minutnik, a gdy stoi, czeka na nich norma najbliższego nawyku. Pod spodem pozostałe nawyki na dziś. */
public class WidzetDyscyplina extends Widzet {

    @Override
    String nazwa() {
        return "dyscyplina";
    }

    @Override
    String cel() {
        return "dyscyplina";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = new Tresc();
        t.klucz = "d";
        List<Nawyk> n = nawyki(dane), reszta = new ArrayList<>();
        int zr = zrobione(n), ile = n.size();
        boolean masz = "maszynopis".equals(styl);
        long zostalo = Minutnik.stan(c).getLong("koniec", 0) - System.currentTimeMillis();
        String nazwa = "", stan;
        Nawyk glowny = null;
        if (zostalo > 0) {
            nazwa = Minutnik.stan(c).getString("tytul", "");
            stan = masz ? "w toku ..." : "w toku";
            t.tyka = true;
            t.cyfry = zostalo >= 3600000 ? "       " : "     ";
            for (Nawyk x : n) if (glowny == null && !x.zrobiony && x.nazwa.equals(nazwa)) glowny = x;
        } else {
            for (Nawyk x : n) if (glowny == null && !x.zrobiony) glowny = x;
            if (glowny != null) {
                nazwa = glowny.nazwa;
                stan = glowny.godz.isEmpty() ? "dziś" : "o " + glowny.godz;
                t.cyfry = glowny.min >= 60 ? String.format(Locale.ROOT, "%d:%02d:00", Math.min(9, glowny.min / 60), glowny.min % 60) : String.format(Locale.ROOT, "%02d:00", glowny.min);
            } else {
                nazwa = ile > 0 ? "Komplet" : "Wolne";
                stan = ile > 0 ? "na dziś" : "bez planu";
                t.cyfry = "00:00";
            }
        }
        t.daj("nazwa", masz ? WidzetMeldunek.male(nazwa) : nazwa);
        t.daj("stan", stan);
        for (Nawyk x : n) if (x != glowny) reszta.add(x);
        reszta.sort((x, y) -> Boolean.compare(x.zrobiony, y.zrobiony)); // najpierw to, co jeszcze przed nami
        for (int i = 0; i < 2 && i < reszta.size(); i++) t.daj("r" + (i + 1), masz ? reszta.get(i).zGodzina().toLowerCase(PL) : reszta.get(i).zGodzina(), reszta.get(i).zrobiony);
        if (!reszta.isEmpty() && !reszta.get(0).zrobiony) t.daj("nast", reszta.get(0).godz);
        t.daj("numer", String.format(Locale.ROOT, "№ %02d%02d", zr, ile));
        String z = zr + " z " + ile;
        t.daj("licznik", masz ? zr + "/" + ile : "kwity".equals(styl) ? z + " przejazdów" : "szuflada".equals(styl) ? (ile == 0 ? "DYSCYPLINA" : "WYKONANO " + zr + " Z " + ile) : z);
        return t;
    }
}
