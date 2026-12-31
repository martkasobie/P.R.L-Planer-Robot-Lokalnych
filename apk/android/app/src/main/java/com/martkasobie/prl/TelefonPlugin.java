package com.martkasobie.prl;

import android.app.AlarmManager;
import android.app.NotificationManager;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ShortcutInfo;
import android.content.pm.ShortcutManager;
import android.graphics.Bitmap;
import android.graphics.drawable.Icon;
import android.net.Uri;
import android.os.Build;
import android.os.PowerManager;
import android.provider.Settings;
import android.util.Base64;
import android.webkit.WebView;
import androidx.core.app.NotificationManagerCompat;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** To, czego nie dają gotowe wtyczki: minutnik ze skupieniem, widżety, wejścia z innych aplikacji i ekrany zgód. */
@CapacitorPlugin(name = "Telefon")
public class TelefonPlugin extends Plugin {

    /** Podnieść razem z INTERFEJS w zloz.mjs, gdy dochodzi coś, czego strona będzie wymagać. */
    static final int INTERFEJS = 3;

    private JSObject odebrane = null;

    @Override
    public void load() {
        przyjmij(getActivity().getIntent());
        skroty();
    }

    /** Skróty po przytrzymaniu ikony. Otwierają aplikację tak samo jak widżety, bez zamykania tego, co już działa. */
    private void skroty() {
        Context c = getContext();
        String[] cele = { "zadanie", "notatka", "kuchnia" };
        int[] nazwy = { R.string.skrot_zadanie, R.string.skrot_notatka, R.string.skrot_kuchnia }, ikony = { R.drawable.skrot_zadanie, R.drawable.skrot_notatka, R.drawable.skrot_kuchnia };
        java.util.List<ShortcutInfo> l = new java.util.ArrayList<>();
        for (int i = 0; i < cele.length; i++) {
            Intent z = new Intent(Intent.ACTION_VIEW, Uri.parse("prl://otworz/" + cele[i]), c, MainActivity.class).addFlags(
                Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP
            );
            l.add(new ShortcutInfo.Builder(c, "skrot-" + cele[i]).setShortLabel(c.getString(nazwy[i])).setIcon(Icon.createWithResource(c, ikony[i])).setIntent(z).setRank(i).build());
        }
        try {
            c.getSystemService(ShortcutManager.class).setDynamicShortcuts(l);
        } catch (Exception e) {
            // ekran główny bez skrótów
        }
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
        o.put("wglad", Skupienie.wglad(c));
        o.put("nakladka", Skupienie.nakladka(c));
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
        Skupienie.przepustka();
        boolean ok;
        if ("skupienie".equals(k)) {
            ok =
                otworz(new Intent("android.settings.NOTIFICATION_POLICY_ACCESS_DETAIL_SETTINGS", pakiet)) ||
                otworz(new Intent(Settings.ACTION_NOTIFICATION_POLICY_ACCESS_SETTINGS));
        } else if ("wglad".equals(k)) {
            ok = otworz(new Intent(Settings.ACTION_USAGE_ACCESS_SETTINGS, pakiet)) || otworz(new Intent(Settings.ACTION_USAGE_ACCESS_SETTINGS));
        } else if ("nakladka".equals(k)) {
            ok = otworz(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, pakiet));
        } else if ("aplikacja".equals(k)) {
            ok = false; // strona informacji o aplikacji
        } else if ("powiadomienia".equals(k)) {
            ok = otworz(new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, p));
        } else if ("budziki".equals(k)) {
            ok = otworz(new Intent("android.settings.REQUEST_SCHEDULE_EXACT_ALARM", pakiet));
        } else {
            ok = otworz(new Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS));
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
        Minutnik.start(
            getContext(),
            call.getString("id", ""),
            call.getString("tytul", ""),
            start,
            koniec,
            Boolean.TRUE.equals(call.getBoolean("skupienie", false)),
            !Boolean.FALSE.equals(call.getBoolean("tykanie", true)),
            !Boolean.FALSE.equals(call.getBoolean("blokada", true))
        );
        call.resolve();
    }

    @PluginMethod
    public void minutnikStop(PluginCall call) {
        Minutnik.stop(getContext());
        call.resolve();
    }

    @PluginMethod
    public void cisza(PluginCall call) {
        Minutnik.cisza(getContext());
        call.resolve();
    }

    /** Samo zaznaczenie pola nie wysuwa klawiatury, jeśli nikt nie dotknął strony (wejście ze skrótu). */
    @PluginMethod
    public void klawiatura(PluginCall call) {
        getActivity().runOnUiThread(() -> {
            WebView w = getBridge().getWebView();
            w.requestFocus();
            WindowCompat.getInsetsController(getActivity().getWindow(), w).show(WindowInsetsCompat.Type.ime());
            call.resolve();
        });
    }

    @PluginMethod
    public void podgladWidzetu(PluginCall call) {
        try {
            java.io.ByteArrayOutputStream b = new java.io.ByteArrayOutputStream();
            Widzet.podglad(getContext(), call.getString("ktory", ""), call.getString("styl", "maszynopis")).compress(Bitmap.CompressFormat.PNG, 100, b);
            JSObject o = new JSObject();
            o.put("obraz", "data:image/png;base64," + Base64.encodeToString(b.toByteArray(), Base64.NO_WRAP));
            call.resolve(o);
        } catch (Exception e) {
            call.reject("Brak podglądu: " + e.getMessage());
        }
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
        Class<?> kl = "dyscyplina".equals(k) ? WidzetDyscyplina.class : WidzetMeldunek.class;
        AppWidgetManager m = AppWidgetManager.getInstance(getContext());
        JSObject o = new JSObject();
        o.put("ok", m.isRequestPinAppWidgetSupported() && m.requestPinAppWidget(new ComponentName(getContext(), kl), null, null));
        call.resolve(o);
    }
}
