package com.martkasobie.prl;

import android.content.Context;
import android.widget.RemoteViews;
import java.util.Calendar;
import org.json.JSONObject;

/** Tablica „Jadłospis” na ten tydzień, z podświetlonym dzisiejszym dniem. */
public class WidzetJadlospis extends Widzet {

    private static final int[] W = { R.id.w0, R.id.w1, R.id.w2, R.id.w3, R.id.w4, R.id.w5, R.id.w6 };
    private static final int[] D = { R.id.d0, R.id.d1, R.id.d2, R.id.d3, R.id.d4, R.id.d5, R.id.d6 };

    @Override
    RemoteViews narysuj(Context c, JSONObject dane) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widzet_jadlospis);
        int dzis = dzienTygodnia();
        Calendar k = Calendar.getInstance();
        k.add(Calendar.DAY_OF_MONTH, -dzis);
        for (int i = 0; i < 7; i++) {
            String o = obiad(dane, k.getTime());
            v.setTextViewText(D[i], o.isEmpty() ? "–" : o.toUpperCase(PL));
            v.setInt(W[i], "setBackgroundResource", i == dzis ? R.drawable.w_dzis : R.drawable.w_wiersz);
            v.setTextColor(D[i], c.getColor(i == dzis ? R.color.prl_czarny : i < dzis ? R.color.prl_kreda_zjedzona : R.color.prl_kreda));
            k.add(Calendar.DAY_OF_MONTH, 1);
        }
        v.setOnClickPendingIntent(R.id.tlo, Minutnik.otworz(c, "kuchnia"));
        return v;
    }
}
