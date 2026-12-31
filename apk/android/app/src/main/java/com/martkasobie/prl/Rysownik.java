package com.martkasobie.prl;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.Shader;
import android.graphics.Typeface;
import android.text.TextPaint;
import android.text.TextUtils;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import org.json.JSONArray;
import org.json.JSONObject;

/**
 * Maluje widżet: gotowe tło (papier, drewno, metal) i na nim napisy własnymi czcionkami aplikacji.
 * Położenie, krój i kolor każdego napisu są w assets/widzety.json, w jednostkach projektu (1 = 1 dp przy pełnej wielkości).
 */
final class Rysownik {

    /** Szerokość jednego bębenka razem z przerwą. */
    private static final float KROK = 19.5f;

    private static JSONObject opis;
    private static Typeface[] kroje;
    private static final Pattern RGB = Pattern.compile("rgba?\\((\\d+), (\\d+), (\\d+)");

    private Rysownik() {}

    static synchronized JSONObject opis(Context c, String styl, String klucz) {
        try {
            if (opis == null) try (InputStream i = c.getAssets().open("widzety.json")) {
                java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
                byte[] b = new byte[16384];
                for (int n; (n = i.read(b)) > 0; ) o.write(b, 0, n);
                opis = new JSONObject(new String(o.toByteArray(), StandardCharsets.UTF_8));
            }
            JSONObject s = opis.optJSONObject(styl);
            if (s == null) s = opis.getJSONObject("maszynopis");
            return s.getJSONObject(klucz);
        } catch (Exception e) {
            throw new IllegalStateException("Brak opisu widżetu " + styl + "/" + klucz, e);
        }
    }

    static synchronized Typeface kroj(Context c, boolean oswald, boolean gruby) {
        if (kroje == null) kroje = new Typeface[] {
            c.getResources().getFont(R.font.courier_zwykly),
            c.getResources().getFont(R.font.courier_gruby),
            c.getResources().getFont(R.font.oswald_sredni),
            c.getResources().getFont(R.font.oswald_gruby),
            c.getResources().getFont(R.font.klapki),
            c.getResources().getFont(R.font.dlugopis)
        };
        return kroje[(oswald ? 2 : 0) + (gruby ? 1 : 0)];
    }

    /** Czcionka z opisu: maszynowa, prosta, klapki tablicy dworcowej albo pismo długopisem. */
    private static Typeface kroj(Context c, JSONObject f) {
        String kr = f.optString("kr");
        kroj(c, false, false);
        return "RC".equals(kr) ? kroje[4] : "Pismo".equals(kr) ? kroje[5] : kroj(c, kr.startsWith("Oswald"), f.optInt("b") == 1);
    }

    static Bitmap rysunek(Context c, String nazwa) {
        int id = c.getResources().getIdentifier(nazwa, "drawable", R.class.getPackage().getName());
        if (id == 0) id = c.getResources().getIdentifier(nazwa, "drawable", c.getPackageName());
        BitmapFactory.Options op = new BitmapFactory.Options();
        op.inScaled = false;
        return id == 0 ? null : BitmapFactory.decodeResource(c.getResources(), id, op);
    }

    static void wklej(Context c, Canvas k, String nazwa, RectF gdzie) {
        Bitmap b = rysunek(c, nazwa);
        if (b == null) return;
        k.drawBitmap(b, null, gdzie, new Paint(Paint.FILTER_BITMAP_FLAG | Paint.ANTI_ALIAS_FLAG));
        b.recycle();
    }

    /** Pismo pogrubione o grubość kreski długopisu. */
    private static void kreska(Paint p, JSONObject f) {
        if (!f.has("gr")) return;
        p.setStyle(Paint.Style.FILL_AND_STROKE);
        p.setStrokeWidth((float) f.optDouble("gr"));
    }

    /** Świecące cyfry, okienka minutników i pismo odręczne: czcionka systemu, bo tylko taką umie tykać ekran główny. */
    static Paint pismoCyfr(JSONObject cf, int ile, float skala) {
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        p.setTypeface(Typeface.create(cf.optString("pismo", "sans-serif"), cf.optInt("b", 1) == 1 ? Typeface.BOLD : Typeface.NORMAL));
        p.setLetterSpacing(.015f);
        p.setTextSize(1000);
        float szer = p.measureText(ile > 5 ? "0:00:00" : "00:00") / 1000;
        p.setTextSize(Math.min((float) cf.optDouble("fs"), (float) cf.optDouble("w") / szer) * skala);
        return p;
    }

    /**
     * Tykające cyfry rysuje ekran główny, a on zna tylko czcionki systemu. Bierzemy więc systemową o równej szerokości
     * znaków: maszynową, a gdyby telefon jej nie miał, zwykłą. Stojące cyfry malujemy tą samą.
     */
    static boolean maszynowa() {
        Paint p = new Paint();
        p.setTypeface(Typeface.create("serif-monospace", Typeface.NORMAL));
        p.setTextSize(100);
        float a = p.measureText("0");
        return Math.abs(a - p.measureText(":")) < .5f && Math.abs(a - p.measureText("1")) < .5f;
    }

    static Paint pismoZegara(float fs) {
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        p.setTypeface(Typeface.create(maszynowa() ? "serif-monospace" : "monospace", Typeface.NORMAL));
        p.setFakeBoldText(true);
        p.setTextSize(fs);
        return p;
    }

    /** Jeden napis: treść i znaczniki, których nie da się odczytać z opisu. */
    static final class Napis {

        final String tekst;
        final boolean zrobione;

        Napis(String tekst, boolean zrobione) {
            this.tekst = tekst;
            this.zrobione = zrobione;
        }
    }

    /**
     * Cały widżet na jednym obrazku. Bez podglądu zostają puste miejsca na to, co porusza ekran główny:
     * tykające cyfry, godzinę i wskazówki.
     */
    static Bitmap maluj(Context c, String styl, Widzet.Tresc t, float skala, boolean podglad) {
        JSONObject o = opis(c, styl, t.klucz);
        float sz = (float) o.optDouble("w"), wy = (float) o.optDouble("h");
        int w = Math.max(1, Math.round(sz * skala)), h = Math.max(1, Math.round(wy * skala));
        Bitmap b = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888);
        b.setDensity(c.getResources().getDisplayMetrics().densityDpi);
        Canvas k = new Canvas(b);
        k.setDensity(Bitmap.DENSITY_NONE);
        k.scale(skala, skala);
        RectF calosc = new RectF(0, 0, sz, wy);
        wklej(c, k, "w_" + styl + "_" + t.klucz, calosc);
        if (t.cyfry != null && o.has("beb")) bebenki(k, o.optJSONArray("beb"), t.cyfry);
        JSONArray r = o.optJSONArray("rys");
        for (int i = 0; r != null && i < r.length(); i++) Rysunki.maluj(c, k, r.optJSONObject(i), t);
        JSONArray p = o.optJSONArray("pola");
        for (int i = 0; p != null && i < p.length(); i++) {
            JSONObject f = p.optJSONObject(i);
            Napis n = t.napisy.get(f.optString("id"));
            if (n != null && !n.tekst.isEmpty()) napis(c, k, wolne(o, p, f, t), n);
        }
        JSONObject cf = o.optJSONObject("cyf"), ta = o.optJSONObject("tarcza");
        if (podglad && ta != null) {
            java.time.LocalTime g = java.time.LocalTime.now();
            Rysunki.wskazowka(c, k, ta, "w_" + styl + "_godz", (g.getHour() % 12 + g.getMinute() / 60f) * 30);
            Rysunki.wskazowka(c, k, ta, "w_" + styl + "_min", g.getMinute() * 6);
        }
        if (cf != null && t.cyfry != null) {
            Paint q = pismoCyfr(cf, t.cyfry.length(), 1);
            q.setColor(kolor(cf.optString("k")));
            kreska(q, cf);
            if (cf.has("sw")) q.setShadowLayer(6, 0, 0, kolor(cf.optString("sw")));
            k.drawText(t.cyfry, (float) cf.optDouble("x") + ((float) cf.optDouble("w") - q.measureText(t.cyfry)) / 2, (float) cf.optDouble("y"), q);
        }
        if (podglad && o.has("nakl")) wklej(c, k, "w_" + styl + "_n", calosc);
        return b;
    }

    /** Zadanie nie może wejść na „i jeszcze 2” ani na przycisk plusa w tym samym wierszu: wtedy ma mniej miejsca. */
    private static JSONObject wolne(JSONObject o, JSONArray pola, JSONObject f, Widzet.Tresc t) {
        String id = f.optString("id");
        if (!id.matches("z\\d") || !(f.optDouble("mx") > 0) || "klapki".equals(f.optString("f"))) return f;
        double x = f.optDouble("x"), y = f.optDouble("y"), mx = f.optDouble("mx"), kon = x + mx;
        Napis w = t.napisy.get("wiecej");
        for (int i = 0; w != null && !w.tekst.isEmpty() && i < pola.length(); i++) {
            JSONObject g = pola.optJSONObject(i);
            if ("wiecej".equals(g.optString("id")) && Math.abs(g.optDouble("y") - y) < 8 && !"end".equals(g.optString("a"))) kon = Math.min(kon, (g.has("box") ? g.optJSONArray("box").optDouble(0) : g.optDouble("x")) - 8);
        }
        JSONArray q = o.optJSONArray("plus");
        if (q != null && q.optDouble(0) > x && y > q.optDouble(1) && y - f.optDouble("fs") * .7 < q.optDouble(1) + q.optDouble(3)) kon = Math.min(kon, q.optDouble(0) - 8);
        if (kon >= x + mx) return f;
        if ("tasma".equals(f.optString("f"))) kon -= 9; // papier taśmy wystaje poza napis
        try {
            return new JSONObject(f.toString()).put("mx", kon - x);
        } catch (Exception e) {
            return f;
        }
    }

    static int kolor(String s) {
        Matcher m = RGB.matcher(s);
        return m.find() ? Color.rgb(Integer.parseInt(m.group(1)), Integer.parseInt(m.group(2)), Integer.parseInt(m.group(3))) : 0xFF1C1917;
    }

    private static void napis(Context c, Canvas k, JSONObject f, Napis n) {
        String forma = f.optString("f");
        float fs = (float) f.optDouble("fs"), mx = (float) f.optDouble("mx"), sr = (float) f.optDouble("sr");
        TextPaint p = new TextPaint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        p.setTypeface(kroj(c, f));
        p.setTextSize(fs);
        p.setLetterSpacing((float) f.optDouble("ls"));
        kreska(p, f);
        p.setColor(n.zrobione ? 0xFF6D655A : "iksy".equals(forma) || "kres".equals(forma) || "kwn".equals(forma) ? 0xFF1F1B18 : kolor(f.optString("k")));
        boolean kratka = ("kw".equals(forma) && !n.tekst.startsWith("\u0001")) || "kwn".equals(forma);
        String t = n.tekst.startsWith("\u0001") ? n.tekst.substring(1) : n.tekst;
        if (f.has("sw")) p.setShadowLayer(3, 0, 0, kolor(f.optString("sw")));
        if ("klapki".equals(forma)) {
            Rysunki.klapki(k, f, t.toUpperCase(Widzet.PL), p);
            return;
        }
        if ("chip".equals(forma)) {
            Rysunki.etykieta(k, f, t, p);
            return;
        }
        if ("lam".equals(forma)) {
            Rysunki.dwieLinie(k, f, t, p);
            return;
        }
        if ("pasek".equals(forma)) {
            Rysunki.pasek(c, k, f, t.toUpperCase(Widzet.PL), p);
            return;
        }
        if ("strz".equals(forma)) Rysunki.strzalka(k, (float) f.optDouble("x") - 14, (float) f.optDouble("y") - 10, p.getColor());
        if ("tasma".equals(forma)) t = t.toUpperCase(Widzet.PL);
        float odst = kratka ? fs * 1.22f : 0;
        if (mx > 0) t = TextUtils.ellipsize(t, p, mx - odst, TextUtils.TruncateAt.END).toString();
        float szer = p.measureText(t);
        if ("tasma".equals(forma)) {
            JSONArray q = f.optJSONArray("box");
            float x = (float) q.optDouble(0), y = (float) q.optDouble(1), h = (float) q.optDouble(2), od = (float) q.optDouble(3);
            Paint t1 = new Paint(Paint.ANTI_ALIAS_FLAG);
            t1.setColor(kolor(f.optString("tlo")));
            t1.setShadowLayer(3, 0, 1, 0xB3000000);
            k.drawRoundRect(x, y, x + szer + 2 * od, y + h, 1, 1, t1);
            k.drawText(t, x + od, (float) f.optDouble("y"), p);
            return;
        }
        k.save();
        k.translate((float) f.optDouble("x"), (float) f.optDouble("y"));
        k.rotate((float) f.optDouble("r"));
        String wyr = f.optString("a");
        float x = sr > 0 ? (sr - szer) / 2 : "middle".equals(wyr) ? -szer / 2 : "end".equals(wyr) ? -szer : 0;
        if (kratka) {
            float a = fs * .72f;
            Paint r = new Paint(Paint.ANTI_ALIAS_FLAG);
            r.setStyle(Paint.Style.STROKE);
            r.setStrokeWidth(1.4f);
            r.setColor(p.getColor());
            k.drawRect(.7f, -a + .7f, a - .7f, -.7f, r);
            if (n.zrobione) {
                r.setColor(0xFFA32020);
                r.setStrokeWidth(1.8f);
                k.drawLine(2.2f, -a + 2.2f, a - 2.2f, -2.2f, r);
                k.drawLine(2.2f, -2.2f, a - 2.2f, -a + 2.2f, r);
            }
            x += odst;
        }
        k.drawText(t, x, 0, p);
        if (n.zrobione && "iksy".equals(forma)) {
            p.setTypeface(kroj(c, false, true));
            p.setColor(0xFF1F1B18);
            StringBuilder iks = new StringBuilder();
            for (int i = 0; i < t.length(); i++) iks.append('x');
            k.drawText(iks.toString(), x, .5f, p);
        } else if (n.zrobione && !"bez".equals(forma)) {
            p.setStrokeWidth(1.1f);
            k.drawLine(x, -fs * .24f, x + szer, -fs * .24f, p);
        }
        k.restore();
    }

    /** Wymiary bębenków: x, y pierwszej cyfry, krok, szerokość i wysokość, wielkość pisma, linia pisma. */
    static float[] uklad(JSONArray q, int ile) {
        float x = (float) (q.optDouble(0) + q.optDouble(4, 0)), y = (float) q.optDouble(1), h = (float) q.optDouble(3);
        float krok = 5 * KROK / ile;
        Paint p = pismoZegara(1000);
        float fs = krok / p.measureText("0") * 1000; // cyfry zajmują dokładnie jeden bębenek
        Rect r = new Rect();
        p.getTextBounds("0", 0, 1, r);
        return new float[] { x + 3, y + 3, krok, krok - 1.5f, h, fs, y + 3 + h / 2 - (r.top + r.bottom) / 2f * fs / 1000 };
    }

    private static void bebenki(Canvas k, JSONArray q, String cyfry) {
        int ile = cyfry.length();
        float[] u = uklad(q, ile);
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
        RectF r = new RectF(u[0] - 3, u[1] - 3, u[0] + ile * u[2] + 1.5f, u[1] + u[4] + 3);
        p.setColor(0xFF1C1917);
        p.setShadowLayer(2.5f, 0, 1, 0x80000000);
        k.drawRoundRect(r, 3, 3, p);
        p.clearShadowLayer();
        p.setStyle(Paint.Style.STROKE);
        p.setColor(0xFF57524C);
        r.inset(.5f, .5f);
        k.drawRoundRect(r, 3, 3, p);
        p.setStyle(Paint.Style.FILL);
        float[] gdzie = { 0, .32f, .5f, .68f, 1 };
        int[][] barwy = {
            { 0xFF8D8675, 0xFFF7F1E3, 0xFFFFFAF0, 0xFFEFE7D4, 0xFF8D8675 },
            { 0xFF5F594C, 0xFFC9C1AE, 0xFFD6CEBB, 0xFFBEB59F, 0xFF5F594C },
            { 0xFF470D0D, 0xFF94211F, 0xFFA32826, 0xFF8C1C1C, 0xFF470D0D }
        };
        Paint pt = pismoZegara(u[5]);
        for (int i = 0; i < ile; i++) {
            int rodz = i >= ile - 2 ? 2 : (ile - i) % 3 == 0 ? 1 : 0; // dwukropki stoją co trzecie miejsce od końca
            float x = u[0] + i * u[2];
            p.setShader(new LinearGradient(0, u[1], 0, u[1] + u[4], barwy[rodz], gdzie, Shader.TileMode.CLAMP));
            k.drawRoundRect(x, u[1], x + u[3], u[1] + u[4], 1, 1, p);
            String z = String.valueOf(cyfry.charAt(i));
            pt.setColor(rodz == 2 ? 0xFFF7F1E3 : 0xFF1C1917);
            if (!" ".equals(z)) k.drawText(z, x + (u[3] - pt.measureText(z)) / 2, u[6], pt);
        }
    }
}
