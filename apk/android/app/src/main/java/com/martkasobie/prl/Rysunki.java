package com.martkasobie.prl;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.text.TextPaint;
import android.text.TextUtils;
import java.time.LocalDate;
import java.util.List;
import org.json.JSONObject;

/** Ruchome części widżetów: podziałki, wskazówki, klapki, liczba dnia z kawałków papieru i kartka miesiąca. */
final class Rysunki {

    private static final int CZERN = 0xFF1C1917, CZERWIEN = 0xFF8C1C1C;

    private Rysunki() {}

    private static float f(JSONObject o, String k) {
        return (float) o.optDouble(k);
    }

    private static Paint farba(int kolor) {
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
        p.setColor(kolor);
        return p;
    }

    private static Paint kreska(int kolor, float gr) {
        Paint p = farba(kolor);
        p.setStyle(Paint.Style.STROKE);
        p.setStrokeWidth(gr);
        return p;
    }

    private static TextPaint pismo(Typeface t, float fs, int kolor) {
        TextPaint p = new TextPaint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        p.setTypeface(t);
        p.setTextSize(fs);
        p.setColor(kolor);
        return p;
    }

    static void maluj(Context c, Canvas k, JSONObject o, Widzet.Tresc t) {
        switch (o.optString("t")) {
            case "pas": pas(c, k, o, Math.min(t.minuty, 59.5f)); break;
            case "luk": luk(k, o, Math.min(t.minuty, 60f)); break;
            case "skala": skala(k, o, t); break;
            case "alarm": if (t.alarm >= 0) alarm(k, o, t.alarm); break;
            case "kropki": kropki(k, o, t); break;
            case "liczba": liczba(c, k, o, t.dzien.getDayOfMonth()); break;
            case "dziurki": if (t.skasowane[o.optInt("nr")]) dziurki(k, f(o, "cx"), f(o, "cy")); break;
            case "siatka": siatka(c, k, o, t); break;
            default: break;
        }
    }

    static void wskazowka(Context c, Canvas k, JSONObject o, String rys, float kat) {
        float x = f(o, "cx"), y = f(o, "cy"), r = f(o, "R");
        k.save();
        k.rotate(kat, x, y);
        Rysownik.wklej(c, k, rys, new RectF(x - r, y - r, x + r, y + r));
        k.restore();
    }

    /** Minuty na obwodzie jajka: przy strzałce stoi tyle, ile zostało. */
    private static void pas(Context c, Canvas k, JSONObject o, float v) {
        float cx = f(o, "cx"), rx = f(o, "rx"), dol = f(o, "cy") + f(o, "h");
        TextPaint p = pismo(Rysownik.kroj(c, true, true), f(o, "fs"), 0xFF241C14);
        for (int n = 0; n < 60; n++) {
            float th = ((n - v + 90) % 60 - 30) * 6;
            if (Math.abs(th) > 76) continue;
            float s = (float) Math.sin(Math.toRadians(th)), co = (float) Math.cos(Math.toRadians(th)), x = cx + rx * s, y = dol + 5 * co;
            boolean piec = n % 5 == 0;
            k.drawLine(x, y - 1, x, y - (piec ? 7 : 4.5f), kreska(0xFF241C14, (piec ? 1.7f : .8f) * Math.max(co, .4f)));
            if (!piec) continue;
            String l = String.valueOf(n);
            k.save();
            k.translate(x, y - 9);
            k.scale(Math.max(co, .25f), 1);
            k.drawText(l, -p.measureText(l) / 2, 0, p);
            k.restore();
        }
    }

    /** Minutnik stołowy: czerwone pole od zera do wskazówki. */
    private static void luk(Canvas k, JSONObject o, float v) {
        float cx = f(o, "cx"), cy = f(o, "cy"), kat = -78 + v * 2.6f;
        if (v > 0) k.drawArc(new RectF(cx - 66, cy - 66, cx + 66, cy + 66), -168, v * 2.6f, false, kreska(0xFFA82A1E, 7));
        Path w = new Path();
        w.moveTo(-3.5f, -52);
        w.lineTo(-1, -97);
        w.lineTo(1, -97);
        w.lineTo(3.5f, -52);
        w.close();
        Paint p = farba(CZERWIEN);
        p.setShadowLayer(1.5f, 0, 1.2f, 0x80000000);
        k.save();
        k.translate(cx, cy);
        k.rotate(kat);
        k.drawPath(w, p);
        k.restore();
    }

    private static float naSkali(float godz) {
        return 14 + (Math.max(5.6f, Math.min(24.4f, godz)) - 6) / 18 * 146;
    }

    /** Skala radia: kropki to godziny nawyków, czerwona wskazówka pokazuje teraz. */
    private static void skala(Canvas k, JSONObject o, Widzet.Tresc t) {
        float x = f(o, "x"), y = f(o, "y");
        for (float[] n : t.punkty) k.drawCircle(x + naSkali(n[0]), y + 33, 2.8f, farba(n[1] > 0 ? 0xFF8A7F6E : 0xFFA32020));
        java.time.LocalTime g = java.time.LocalTime.now();
        float w = x + naSkali(g.getHour() + g.getMinute() / 60f);
        k.drawLine(w, y + 1, w, y + 37, kreska(0xFFD02418, 2));
    }

    /** Czerwona wskazówka budzika na godzinie najbliższego nawyku. */
    private static void alarm(Canvas k, JSONObject o, float godz) {
        float r = f(o, "R");
        Path w = new Path();
        w.moveTo(-1.1f, 4);
        w.lineTo(-1.1f, -r * .42f);
        w.lineTo(-3.2f, -r * .47f);
        w.lineTo(0, -r * .57f);
        w.lineTo(3.2f, -r * .47f);
        w.lineTo(1.1f, -r * .42f);
        w.lineTo(1.1f, 4);
        w.close();
        k.save();
        k.translate(f(o, "cx"), f(o, "cy"));
        k.rotate(godz % 12 * 30);
        k.drawPath(w, farba(0xFFB02418));
        k.restore();
    }

    /** Lampki wykonanych nawyków i napis za ostatnią z nich. */
    private static void kropki(Canvas k, JSONObject o, Widzet.Tresc t) {
        float x = f(o, "cx"), y = f(o, "cy");
        int ile = t.ile > 6 ? 0 : t.ile;
        for (int i = 0; i < ile; i++) {
            k.drawCircle(x + i * 14, y, 4.5f, farba(i < t.zrobione ? 0xFFC0342A : 0xFF2A2420));
            k.drawCircle(x + i * 14, y, 4.5f, kreska(0xFF8A4A40, .8f));
        }
        if (t.licznik == null) return;
        t.licznik.setTextSize(11.5f);
        t.licznik.setColor(0xFFF4ECD8);
        t.licznik.setLetterSpacing(.05f);
        k.drawText(t.ile == 0 ? "brak" : t.zrobione + " z " + t.ile, x + (ile == 0 ? -4 : (ile - 1) * 14 + 11), y + 4, t.licznik);
    }

    /** Tablica dworcowa: każda litera na osobnej klapce. */
    static void klapki(Canvas k, JSONObject o, String s, Paint p) {
        int n = o.optInt("n");
        float cw = f(o, "cw"), x = f(o, "x"), y = f(o, "y"), sy = f(o, "sy");
        if (s.length() > n) s = s.substring(0, n - 1).trim() + "…";
        Paint l = kreska(0xCC0A0806, .8f);
        for (int i = 0; i < s.length(); i++) {
            String z = s.substring(i, i + 1);
            if (" ".equals(z)) continue;
            k.drawText(z, x + i * cw + (cw - 1.4f - p.measureText(z)) / 2, y, p);
            k.drawLine(x + i * cw, sy, x + i * cw + cw - 1.4f, sy, l);
        }
    }

    static void strzalka(Canvas k, float x, float y, int kolor) {
        Path w = new Path();
        w.moveTo(x, y);
        w.lineTo(x + 7, y + 4.5f);
        w.lineTo(x, y + 9);
        w.close();
        k.drawPath(w, farba(kolor));
    }

    /** Wpis (szary) albo święto (miodowe, treść zaczyna się znakiem 2). */
    static void etykieta(Canvas k, JSONObject o, String s, TextPaint p) {
        boolean swieto = s.startsWith("\u0002");
        if (swieto) s = s.substring(1);
        s = TextUtils.ellipsize(s, p, f(o, "mx"), TextUtils.TruncateAt.END).toString();
        float x = (float) o.optJSONArray("box").optDouble(0), y = (float) o.optJSONArray("box").optDouble(1), h = (float) o.optJSONArray("box").optDouble(2), od = (float) o.optJSONArray("box").optDouble(3);
        k.drawRect(x, y, x + p.measureText(s) + 2 * od, y + h, farba(swieto ? 0xFFDCBD7C : 0xFFD1D5DB));
        p.setColor(swieto ? 0xFF6D1512 : CZERN);
        k.drawText(s, x + od, f(o, "y"), p);
    }

    /** Nazwa nawyku na karteczce: krótka w jednej linii, dłuższa w dwóch. */
    static void dwieLinie(Canvas k, JSONObject o, String s, TextPaint p) {
        float x = f(o, "x"), y = f(o, "y"), lh = f(o, "lh"), mx = f(o, "mx");
        // długie słowo: pismo trochę mniejsze, zamiast obcinać końcówkę
        for (String sl : s.split(" ")) while (p.measureText(sl) > mx && p.getTextSize() > f(o, "fs") * .78f) p.setTextSize(p.getTextSize() - .5f);
        if (p.measureText(s) <= mx) {
            k.drawText(s, x - p.measureText(s) / 2, y + lh / 2, p);
            return;
        }
        int gdzie = -1;
        for (int i = s.indexOf(' '); i > 0; i = s.indexOf(' ', i + 1)) if (p.measureText(s, 0, i) <= mx) gdzie = i;
        String a = gdzie < 0 ? s : s.substring(0, gdzie), b = gdzie < 0 ? "" : s.substring(gdzie + 1);
        a = TextUtils.ellipsize(a, p, mx, TextUtils.TruncateAt.END).toString();
        b = TextUtils.ellipsize(b, p, mx, TextUtils.TruncateAt.END).toString();
        k.drawText(a, x - p.measureText(a) / 2, b.isEmpty() ? y + lh / 2 : y, p);
        if (!b.isEmpty()) k.drawText(b, x - p.measureText(b) / 2, y + lh, p);
    }

    /** Naklejony pasek telegramu, tak długi jak napis: oba urwane końce i środek z jednej długiej taśmy (330 na 17,5, z cieniem 3 dookoła). */
    static void pasek(Context c, Canvas k, JSONObject o, String s, TextPaint p) {
        android.graphics.Bitmap b = Rysownik.rysunek(c, "w_kwity_tasma");
        String t = TextUtils.ellipsize(s, p, f(o, "mx"), TextUtils.TruncateAt.END).toString();
        float sz = p.measureText(t) + 14, x = f(o, "x") - 7, y = f(o, "y") - 13;
        k.save();
        k.rotate(f(o, "r"), x, y);
        if (b != null) {
            float g = b.getWidth() / 336f, kon = 13; // punktów obrazka na jednostkę, długość końcówki
            Paint q = new Paint(Paint.FILTER_BITMAP_FLAG | Paint.ANTI_ALIAS_FLAG);
            int h = b.getHeight(), a = Math.round((sz + 6 - kon) * g), z = Math.round((336 - kon) * g);
            k.drawBitmap(b, new android.graphics.Rect(0, 0, a, h), new RectF(x - 3, y - 3, x + sz + 3 - kon, y + 21), q);
            k.drawBitmap(b, new android.graphics.Rect(z, 0, b.getWidth(), h), new RectF(x + sz + 3 - kon, y - 3, x + sz + 3, y + 21), q);
            b.recycle();
        }
        k.drawText(t, x + 7, y + 13, p);
        k.restore();
    }

    /** Ślad kasownika: prawdziwe dziury, przez które widać tapetę. */
    private static void dziurki(Canvas k, float x, float y) {
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG), brzeg = kreska(0x663A2614, .7f);
        p.setXfermode(new android.graphics.PorterDuffXfermode(android.graphics.PorterDuff.Mode.CLEAR));
        float[] d = { -10, -10, 0, -10, 10, -4, -5, 0, 5, 7, -10, 10 };
        for (int i = 0; i < d.length; i += 2) {
            k.drawCircle(x + d[i], y + d[i + 1], 2.6f, p);
            k.drawCircle(x + d[i], y + d[i + 1], 2.8f, brzeg);
        }
    }

    /** Liczba dnia ułożona z dużych kawałków papieru, na karteczce z tła. */
    private static void liczba(Context c, Canvas k, JSONObject o, int n) {
        String s = String.valueOf(n);
        float w = f(o, "w"), h = f(o, "h"), wys = h * .74f, u = wys / 1.6f, x = f(o, "x") + (w - u * (s.length() * 1.22f - .22f)) / 2, y = f(o, "y") + (h - wys) / 2 - 1;
        for (int i = 0; i < s.length(); i++) {
            float l = x + i * 1.22f * u - .17f * u, g = y - .13f * u;
            Rysownik.wklej(c, k, "w_cyfra" + s.charAt(i), new RectF(l, g, l + 1.34f * u, g + 1.9f * u));
        }
    }

    /** Kartka miesiąca: dni, święta, wpisy i ołówkowe kółko na dzisiaj. */
    private static void siatka(Context c, Canvas k, JSONObject o, Widzet.Tresc t) {
        LocalDate pierwszy = t.miesiac, dzis = LocalDate.now();
        int puste = pierwszy.getDayOfWeek().getValue() - 1, dni = pierwszy.lengthOfMonth(), rzedy = Kalendarz.rzedy(pierwszy);
        float x0 = f(o, "x"), y0 = f(o, "y"), kol = f(o, "w") / 7, rz = f(o, "h") / rzedy, wys = 10.5f;
        TextPaint p = pismo(Rysownik.kroj(c, true, false), 13.5f, CZERN), e = pismo(Rysownik.kroj(c, true, true), 8, CZERN);
        for (int r = 1; r < rzedy; r++) k.drawLine(x0, y0 + r * rz - .5f, x0 + 7 * kol, y0 + r * rz - .5f, kreska(0xFFC2AB7C, 1));
        for (int d = 1; d <= dni; d++) {
            int i = puste + d - 1;
            float x = x0 + i % 7 * kol, y = y0 + i / 7 * rz;
            LocalDate data = pierwszy.withDayOfMonth(d);
            List<Kalendarz.Wpis> w = Kalendarz.wpisy(t.dane, data, true);
            boolean wolne = i % 7 > 4;
            for (Kalendarz.Wpis q : w) wolne |= q.wolne;
            p.setColor(wolne ? CZERWIEN : CZERN);
            k.drawText(String.valueOf(d), x + 5, y + f(o, "by"), p);
            if (data.equals(dzis)) Rysownik.wklej(c, k, "w_olowek", new RectF(x - 1, y - 3, x + 27, y + 19));
            int miejsc = rz >= 37 ? 2 : 1;
            for (int j = 0; j < w.size() && j < miejsc; j++) {
                Kalendarz.Wpis q = w.get(j);
                float gy = y + 16.4f + j * (wys - .3f);
                String s = j == miejsc - 1 && w.size() > miejsc ? "+" + (w.size() - miejsc + 1) + " więcej" : q.tekst;
                boolean sw = q.swieto && s.equals(q.tekst);
                k.drawRect(x + 1, gy, x + kol - 1, gy + wys - .7f, farba(sw ? 0xFFDCBD7C : 0xFFD1D5DB));
                e.setColor(sw ? 0xFF6D1512 : CZERN);
                s = TextUtils.ellipsize(s, e, kol - 3, TextUtils.TruncateAt.END).toString();
                k.drawText(s, x + (kol - e.measureText(s)) / 2, gy + 7.9f, e);
            }
        }
    }
}
