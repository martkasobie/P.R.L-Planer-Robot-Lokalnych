package com.martkasobie.prl;

import android.content.Context;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import org.json.JSONObject;

/** Odlicza minutnik, a gdy stoi, pokazuje godzinę albo normę najbliższego nawyku. */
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
    String domyslny() {
        return "n2";
    }

    @Override
    Tresc tresc(Context c, String styl, JSONObject dane) {
        Tresc t = new Tresc();
        List<Nawyk> n = nawyki(dane), reszta = new ArrayList<>();
        int zr = zrobione(n), ile = n.size();
        long zostalo = Minutnik.stan(c).getLong("koniec", 0) - System.currentTimeMillis();
        String nazwa = "", stan;
        Nawyk glowny = null;
        if (zostalo > 0) {
            nazwa = Minutnik.stan(c).getString("tytul", "");
            stan = "w toku";
            t.tyka = true;
            t.dluga = zostalo >= 3600000;
            t.minuty = zostalo / 60000f;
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
        t.klucz = t.tyka ? "dr" : "d";
        t.zegar = !t.tyka && !"n2".equals(styl); // stojący minutnik ustępuje miejsca godzinie; zegarek w etui ma ją na tarczy
        if (t.zegar) t.cyfry = null;
        t.daj("nazwa", nazwa);
        for (Nawyk x : n) if (x != glowny) reszta.add(x);
        reszta.sort((x, y) -> Boolean.compare(x.zrobiony, y.zrobiony)); // najpierw to, co jeszcze przed nami
        Nawyk nast = reszta.isEmpty() || reszta.get(0).zrobiony ? null : reszta.get(0);
        String kropka = "b5".equals(styl) ? " • " : " – ", linia = t.tyka ? nazwa + kropka + stan : glowny != null ? glowny.zGodzina() : ile > 0 ? "Komplet na dziś" : "Dziś wolne";
        t.daj("linia", linia);
        t.daj("linia5", linia);
        t.daj("potem", nast == null ? "" : "potem " + nast.zGodzina());
        t.daj("potemg", !t.tyka ? stan : nast == null || nast.godz.isEmpty() ? "w toku" : "potem " + nast.godz);
        t.daj("licznik5", zr + " / " + ile);
        t.daj("licznik", zr + " z " + ile);
        for (Nawyk x : n) if (!x.godz.isEmpty()) t.punkty.add(new float[] { x.oKtorej(), x.zrobiony ? 1 : 0 });
        return t;
    }
}
