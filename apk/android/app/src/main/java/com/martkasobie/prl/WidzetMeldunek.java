package com.martkasobie.prl;

import android.content.Context;
import android.view.View;
import android.widget.RemoteViews;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONObject;

/** „Meldunek dnia”: zadania z czynu społecznego, dzisiejszy obiad i stan nawyków. */
public class WidzetMeldunek extends Widzet {

    private static final int[] WIERSZE = { R.id.z1, R.id.z2, R.id.z3, R.id.z4 };

    @Override
    RemoteViews narysuj(Context c, JSONObject dane) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widzet_meldunek);
        v.setTextViewText(R.id.data, new SimpleDateFormat("EEEE, d MMMM", PL).format(new Date()).toUpperCase(PL));
        JSONArray z = dane.optJSONArray("zadania");
        int jest = z == null ? 0 : z.length(), ile = dane.optInt("ile", jest);
        for (int i = 0; i < WIERSZE.length; i++) {
            boolean wiecej = i == WIERSZE.length - 1 && ile > WIERSZE.length;
            v.setViewVisibility(WIERSZE[i], i < jest ? View.VISIBLE : View.GONE);
            if (i < jest) v.setTextViewText(WIERSZE[i], wiecej ? "… i jeszcze " + (ile - i) : "☐ " + z.optString(i));
        }
        v.setViewVisibility(R.id.pusto, jest == 0 ? View.VISIBLE : View.GONE);
        String o = obiad(dane, new Date());
        v.setTextViewText(R.id.obiad, o.isEmpty() ? "obiad: nie wpisano" : "obiad: " + o);
        List<Nawyk> n = nawyki(dane);
        int zr = 0;
        for (Nawyk x : n) if (x.zrobiony) zr++;
        v.setTextViewText(R.id.nawyki, n.isEmpty() ? "" : "nawyki " + zr + " z " + n.size());
        v.setOnClickPendingIntent(R.id.tlo, Minutnik.otworz(c, "dzis"));
        v.setOnClickPendingIntent(R.id.dodaj, Minutnik.otworz(c, "zadanie"));
        v.setOnClickPendingIntent(R.id.obiad, Minutnik.otworz(c, "kuchnia"));
        v.setOnClickPendingIntent(R.id.nawyki, Minutnik.otworz(c, "dyscyplina"));
        return v;
    }
}
