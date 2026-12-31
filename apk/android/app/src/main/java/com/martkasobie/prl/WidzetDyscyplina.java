package com.martkasobie.prl;

import android.content.Context;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import org.json.JSONObject;

/** Na bębenkach odlicza minutnik, a gdy stoi, czeka na nich norma najbliższego nawyku. Pod spodem pozostałe nawyki na dziś. */
public class WidzetDyscyplina extends Widzet {

    private static final List<String> ZEGAROWE = java.util.Arrays.asList("b2", "b5", "k2", "k4", "n2");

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
        boolean zegarowy = ZEGAROWE.contains(styl); // w tych wyglądach stojący minutnik ustępuje miejsca godzinie
        List<Nawyk> n = nawyki(dane), reszta = new ArrayList<>();
        int zr = zrobione(n), ile = n.size();
        boolean masz = "maszynopis".equals(styl), bilety = "kwity".equals(styl);
        long zostalo = Minutnik.stan(c).getLong("koniec", 0) - System.currentTimeMillis();
        String nazwa = "", stan;
        Nawyk glowny = null;
        if (zostalo > 0) {
            nazwa = Minutnik.stan(c).getString("tytul", "");
            stan = masz ? "w toku ..." : "w toku";
            t.tyka = true;
            t.dluga = zostalo >= 3600000;
            if (!zegarowy) t.cyfry = t.dluga ? "       " : "     ";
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
        t.klucz = (zegarowy || bilety) && t.tyka ? "dr" : "d";
        t.zegar = zegarowy && !t.tyka && !"n2".equals(styl);
        if (t.zegar) t.cyfry = null;
        t.daj("nazwa", masz ? WidzetMeldunek.male(nazwa) : nazwa);
        t.daj("stan", stan);
        for (Nawyk x : n) if (x != glowny) reszta.add(x);
        reszta.sort((x, y) -> Boolean.compare(x.zrobiony, y.zrobiony)); // najpierw to, co jeszcze przed nami
        for (int i = 0; i < 2 && i < reszta.size(); i++) t.daj("r" + (i + 1), masz ? reszta.get(i).zGodzina().toLowerCase(PL) : reszta.get(i).zGodzina(), reszta.get(i).zrobiony);
        if (!reszta.isEmpty() && !reszta.get(0).zrobiony) t.daj("nast", reszta.get(0).godz);
        // dwa następne bilety z paska; zaliczony nawyk ma bilet skasowany
        for (int i = 0; bilety && i < 2 && i < reszta.size(); i++) {
            Nawyk x = reszta.get(i);
            t.daj("b" + (i + 1) + "g", x.godz.isEmpty() ? "dziś" : x.godz, x.zrobiony);
            t.daj("b" + (i + 1) + "n", x.nazwa, x.zrobiony);
            t.skasowane[i] = x.zrobiony;
        }
        if (zegarowy) {
            Nawyk nast = reszta.isEmpty() || reszta.get(0).zrobiony ? null : reszta.get(0);
            String kropka = "b5".equals(styl) ? " • " : " – ", linia = t.tyka ? nazwa + kropka + stan : glowny != null ? glowny.zGodzina() : ile > 0 ? "Komplet na dziś" : "Dziś wolne";
            t.daj("linia", linia);
            t.daj("linia5", linia);
            t.daj("potem", nast == null ? "" : "potem " + nast.zGodzina());
            t.daj("potemg", !t.tyka ? stan : nast == null || nast.godz.isEmpty() ? "w toku" : "potem " + nast.godz);
            t.daj("licznik5", zr + " / " + ile);
            for (Nawyk x : n) if (!x.godz.isEmpty()) t.punkty.add(new float[] { x.oKtorej(), x.zrobiony ? 1 : 0 });
            for (Nawyk x : n) if (t.alarm < 0 && !x.zrobiony && !x.godz.isEmpty() && !(t.tyka && x == glowny)) t.alarm = x.oKtorej();
        }
        t.daj("numer", bilety ? String.format(Locale.ROOT, "%04d", java.time.LocalDate.now().getDayOfYear()) : String.format(Locale.ROOT, "№ %02d%02d", zr, ile));
        String z = zr + " z " + ile;
        t.daj("licznik", masz ? zr + "/" + ile : "szuflada".equals(styl) ? (ile == 0 ? "DYSCYPLINA" : "WYKONANO " + zr + " Z " + ile) : z);
        return t;
    }
}
