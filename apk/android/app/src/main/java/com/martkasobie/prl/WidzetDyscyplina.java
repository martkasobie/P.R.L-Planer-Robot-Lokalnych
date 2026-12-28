package com.martkasobie.prl;

import android.content.Context;
import android.os.SystemClock;
import android.view.View;
import android.widget.RemoteViews;
import java.util.List;
import org.json.JSONObject;

/** Dzisiejsze nawyki, a gdy chodzi minutnik – odliczanie. */
public class WidzetDyscyplina extends Widzet {

    private static final int[] WIERSZE = { R.id.n1, R.id.n2, R.id.n3 };

    @Override
    RemoteViews narysuj(Context c, JSONObject dane) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widzet_dyscyplina);
        List<Nawyk> n = nawyki(dane);
        int zr = 0;
        for (Nawyk x : n) if (x.zrobiony) zr++;
        v.setTextViewText(R.id.licznik, n.isEmpty() ? "" : zr + " z " + n.size());
        boolean b = Minutnik.biegnie(c);
        v.setViewVisibility(R.id.minutnik, b ? View.VISIBLE : View.GONE);
        if (b) {
            long zostalo = Minutnik.stan(c).getLong("koniec", 0) - System.currentTimeMillis();
            v.setChronometerCountDown(R.id.zegar, true);
            v.setChronometer(R.id.zegar, SystemClock.elapsedRealtime() + zostalo, null, true);
            v.setTextViewText(R.id.zadanie, Minutnik.stan(c).getString("tytul", ""));
        } else {
            v.setChronometer(R.id.zegar, SystemClock.elapsedRealtime(), null, false);
        }
        // najpierw to, co jeszcze przed nami
        n.sort((x, y) -> Boolean.compare(x.zrobiony, y.zrobiony));
        int miejsc = b ? 1 : WIERSZE.length;
        for (int i = 0; i < WIERSZE.length; i++) {
            boolean jest = i < n.size() && i < miejsc;
            v.setViewVisibility(WIERSZE[i], jest ? View.VISIBLE : View.GONE);
            if (jest) v.setTextViewText(WIERSZE[i], (n.get(i).zrobiony ? "☑ " : "☐ ") + (n.get(i).godz.isEmpty() ? "" : n.get(i).godz + "  ") + n.get(i).nazwa);
        }
        v.setViewVisibility(R.id.pusto, n.isEmpty() && !b ? View.VISIBLE : View.GONE);
        v.setOnClickPendingIntent(R.id.tlo, Minutnik.otworz(c, "dyscyplina"));
        return v;
    }
}
