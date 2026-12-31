package com.martkasobie.prl;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** Koniec odliczania, uruchomienie telefonu, wgranie nowej wersji, zmiana daty lub zegara. */
public class Zdarzenia extends BroadcastReceiver {

    @Override
    public void onReceive(Context c, Intent i) {
        String a = i.getAction();
        if (Minutnik.AKCJA_TARCZA.equals(a)) {
            Widzet.odswiezTarcze(c);
            return;
        }
        if (Minutnik.AKCJA_KONIEC.equals(a)) {
            Minutnik.koniec(c);
        } else if (Minutnik.AKCJA_CISZA.equals(a)) {
            Minutnik.cisza(c);
            return;
        } else if (Intent.ACTION_BOOT_COMPLETED.equals(a) || Intent.ACTION_MY_PACKAGE_REPLACED.equals(a)) {
            Minutnik.poRestarcie(c);
        }
        Widzet.odswiezWszystkie(c);
    }
}
