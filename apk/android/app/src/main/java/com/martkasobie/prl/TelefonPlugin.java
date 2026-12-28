package com.martkasobie.prl;

import android.app.AlarmManager;
import android.app.NotificationManager;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.os.Build;
import android.os.PowerManager;
import android.provider.Settings;
import androidx.core.app.NotificationManagerCompat;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** To, czego nie dają gotowe wtyczki: minutnik ze skupieniem, widżety, wejścia z innych aplikacji i ekrany zgód. */
@CapacitorPlugin(name = "Telefon")
public class TelefonPlugin extends Plugin {

    /** Podnieść razem z INTERFEJS w zloz.mjs, gdy dochodzi coś, czego strona będzie wymagać. */
    static final int INTERFEJS = 1;

    private JSObject odebrane = null;

    @Override
    public void load() {
        przyjmij(getActivity().getIntent());
    }

    @Override
    protected void handleOnNewIntent(Intent intent) {
        super.handleOnNewIntent(intent);
        if (przyjmij(intent)) notifyListeners("przyszlo", new JSObject());
    }

    /** Zapamiętuje, z czym otwarto aplikację: widżet (prl://otworz/kuchnia) albo tekst udostępniony z innej aplikacji. */
    private boolean przyjmij(Intent i) {
        if (i == null || (i.getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0) return false;
        JSObject o = new JSObject();
        Uri u = i.getData();
        if (u != null && "prl".equals(u.getScheme())) {
            o.put("cel", u.getLastPathSegment());
        } else if (Intent.ACTION_SEND.equals(i.getAction())) {
            String tekst = i.getStringExtra(Intent.EXTRA_TEXT), tytul = i.getStringExtra(Intent.EXTRA_SUBJECT);
            if (tytul == null) tytul = i.getStringExtra(Intent.EXTRA_TITLE);
            if (tekst == null && tytul == null) return false;
            o.put("tekst", tekst == null ? "" : tekst);
            o.put("tytul", tytul == null ? "" : tytul);
        } else {
            return false;
        }
        // przy odtworzeniu ekranu system podaje ten sam zamiar jeszcze raz
        i.setAction(Intent.ACTION_MAIN);
        i.setData(null);
        i.removeExtra(Intent.EXTRA_TEXT);
        i.removeExtra(Intent.EXTRA_SUBJECT);
        i.removeExtra(Intent.EXTRA_TITLE);
        odebrane = o;
        return true;
    }

    @PluginMethod
    public void odbierz(PluginCall call) {
        JSObject o = odebrane == null ? new JSObject() : odebrane;
        odebrane = null;
        call.resolve(o);
    }

    @PluginMethod
    public void stan(PluginCall call) {
        Context c = getContext();
        JSObject o = new JSObject();
        o.put("interfejs", INTERFEJS);
        o.put("wersja", wersja(c));
        o.put("powiadomienia", NotificationManagerCompat.from(c).areNotificationsEnabled());
        o.put("skupienie", c.getSystemService(NotificationManager.class).isNotificationPolicyAccessGranted());
        o.put("budziki", Build.VERSION.SDK_INT < 31 || c.getSystemService(AlarmManager.class).canScheduleExactAlarms());
        o.put("bateria", c.getSystemService(PowerManager.class).isIgnoringBatteryOptimizations(c.getPackageName()));
        call.resolve(o);
    }

    private static String wersja(Context c) {
        try {
            return c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionName;
        } catch (Exception e) {
            return "";
        }
    }

    @PluginMethod
    public void ustawienia(PluginCall call) {
        String k = call.getString("ktore", ""), p = getContext().getPackageName();
        Uri pakiet = Uri.parse("package:" + p);
        boolean ok;
        if ("skupienie".equals(k)) {
            ok =
                otworz(new Intent("android.settings.NOTIFICATION_POLICY_ACCESS_DETAIL_SETTINGS", pakiet)) ||
                otworz(new Intent(Settings.ACTION_NOTIFICATION_POLICY_ACCESS_SETTINGS));
        } else if ("powiadomienia".equals(k)) {
            ok = otworz(new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, p));
        } else if ("budziki".equals(k)) {
            ok = otworz(new Intent("android.settings.REQUEST_SCHEDULE_EXACT_ALARM", pakiet));
        } else {
            ok = otworz(new Intent(Settings.ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, pakiet));
        }
        if (!ok) otworz(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, pakiet));
        call.resolve();
    }

    private boolean otworz(Intent i) {
        try {
            getActivity().startActivity(i);
            return true;
        } catch (Exception e) {
            return false;
        }
    }

    @PluginMethod
    public void minutnikStart(PluginCall call) {
        Long start = call.getLong("start"), koniec = call.getLong("koniec");
        if (start == null || koniec == null) {
            call.reject("Brak czasu minutnika");
            return;
        }
        Minutnik.start(getContext(), call.getString("tytul", ""), start, koniec, Boolean.TRUE.equals(call.getBoolean("skupienie", false)));
        call.resolve();
    }

    @PluginMethod
    public void minutnikStop(PluginCall call) {
        Minutnik.stop(getContext());
        call.resolve();
    }

    @PluginMethod
    public void widzety(PluginCall call) {
        getContext().getSharedPreferences("widzety", Context.MODE_PRIVATE).edit().putString("dane", call.getString("dane", "{}")).apply();
        Widzet.odswiezWszystkie(getContext());
        call.resolve();
    }

    @PluginMethod
    public void dodajWidzet(PluginCall call) {
        String k = call.getString("ktory", "");
        Class<?> kl = "jadlospis".equals(k) ? WidzetJadlospis.class : "dyscyplina".equals(k) ? WidzetDyscyplina.class : WidzetMeldunek.class;
        AppWidgetManager m = AppWidgetManager.getInstance(getContext());
        JSObject o = new JSObject();
        o.put("ok", m.isRequestPinAppWidgetSupported() && m.requestPinAppWidget(new ComponentName(getContext(), kl), null, null));
        call.resolve(o);
    }
}
