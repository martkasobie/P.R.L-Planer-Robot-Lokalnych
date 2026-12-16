// DRUKARNIA GAZETY "ŻYCIE OBYWATELA"
// Raz dziennie pobiera kanały RSS ze stron z gazeta/zrodla.json, wybiera kilka nowych
// artykułów i zapisuje gazeta/dzis.json (nagłówek, krótki wstęp, link, źródło).
// Pełny tekst artykułu zawsze czyta się na stronie źródła.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const KATALOG = path.join(__dirname, 'gazeta');
const PLIK_ZRODLA = path.join(KATALOG, 'zrodla.json');
const PLIK_DZIS = path.join(KATALOG, 'dzis.json');
const PLIK_HISTORIA = path.join(KATALOG, 'historia.json');
const MAKS_WSTEP = 320;
const MAKS_HISTORIA = 400;
const UA = 'Mozilla/5.0 (compatible; PRL-Planer-Gazeta/1.0; +https://martkasobie.github.io/P.R.L-Planer-Robot-Lokalnych/)';

function dataWarszawa(d = new Date()) {
    return new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Warsaw', year: 'numeric', month: '2-digit', day: '2-digit' }).format(d);
}
function czytajJson(plik, domyslnie) { try { return JSON.parse(fs.readFileSync(plik, 'utf8')); } catch (e) { return domyslnie; } }

const ENCJE = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', ndash: '–', mdash: '—', hellip: '…', laquo: '«', raquo: '»', bdquo: '„', rdquo: '”', ldquo: '“', rsquo: '’', lsquo: '‘', oacute: 'ó', Oacute: 'Ó' };
function dekoduj(t) {
    return String(t || '')
        .replace(/&#x([0-9a-f]+);/gi, (_, h) => { try { return String.fromCodePoint(parseInt(h, 16)); } catch (e) { return ''; } })
        .replace(/&#(\d+);/g, (_, d) => { try { return String.fromCodePoint(Number(d)); } catch (e) { return ''; } })
        .replace(/&([a-z]+);/gi, (m, n) => ENCJE[n] !== undefined ? ENCJE[n] : m);
}
function bezCdata(t) { return String(t || '').replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1'); }
function czystyTekst(t) {
    let s = bezCdata(t);
    // opisy w RSS bywają podwójnie zakodowane (&lt;p&gt;) – najpierw rozkoduj, potem zdejmij znaczniki
    if (/&lt;\s*\/?\s*[a-z]/i.test(s)) s = dekoduj(s);
    s = s.replace(/<(script|style)[\s\S]*?<\/\1>/gi, ' ').replace(/<br\s*\/?>/gi, ' ').replace(/<\/p>/gi, ' ').replace(/<[^>]+>/g, ' ');
    s = dekoduj(s).replace(/\s+/g, ' ').trim();
    // typowe dopiski WordPressa
    s = s.replace(/\s*The post .+ appeared first on .+\.?$/i, '').replace(/\s*\[(…|\.\.\.)\]\s*$/, '…');
    return s;
}
function skroc(t, maks) {
    if (t.length <= maks) return t;
    const cut = t.slice(0, maks), i = Math.max(cut.lastIndexOf('. '), cut.lastIndexOf('? '), cut.lastIndexOf('! '));
    if (i > maks * 0.55) return cut.slice(0, i + 1);
    return cut.slice(0, cut.lastIndexOf(' ') > 0 ? cut.lastIndexOf(' ') : maks).replace(/[,;:\s]+$/, '') + '…';
}
function pole(xml, nazwy) {
    for (const n of nazwy) {
        const m = xml.match(new RegExp(`<${n}(?:\\s[^>]*)?>([\\s\\S]*?)<\\/${n}>`, 'i'));
        if (m && m[1].trim()) return m[1];
    }
    return '';
}
function bezpiecznyLink(u, baza) {
    try { const x = new URL(dekoduj(bezCdata(u)).trim(), baza); return (x.protocol === 'https:' || x.protocol === 'http:') ? x.href : null; } catch (e) { return null; }
}
function parsujKanal(xml, zrodlo) {
    const wyniki = [];
    const bloki = xml.match(/<item[\s>][\s\S]*?<\/item>/gi) || xml.match(/<entry[\s>][\s\S]*?<\/entry>/gi) || [];
    for (const b of bloki) {
        const tytul = czystyTekst(pole(b, ['title']));
        let link = pole(b, ['link']);
        if (!link || /^\s*$/.test(bezCdata(link))) {
            const alt = b.match(/<link[^>]*rel=["']alternate["'][^>]*href=["']([^"']+)["']/i) || b.match(/<link[^>]*href=["']([^"']+)["']/i);
            link = alt ? alt[1] : '';
        }
        link = bezpiecznyLink(link, zrodlo.strona || zrodlo.rss);
        if (!link) { const g = pole(b, ['guid', 'id']); if (/^https?:/i.test(bezCdata(g).trim())) link = bezpiecznyLink(g, zrodlo.rss); }
        const wstep = skroc(czystyTekst(pole(b, ['description', 'summary', 'media:description', 'content:encoded', 'content'])), MAKS_WSTEP);
        const dataTxt = czystyTekst(pole(b, ['pubDate', 'published', 'updated', 'dc:date']));
        const czas = Date.parse(dataTxt);
        if (!tytul || !link) continue;
        wyniki.push({ tytul: skroc(tytul, 160), wstep, link, czas: Number.isFinite(czas) ? czas : 0 });
    }
    return wyniki;
}
async function pobierz(url) {
    const ctrl = new AbortController(), t = setTimeout(() => ctrl.abort(), 20000);
    try {
        const r = await fetch(url, { headers: { 'User-Agent': UA, 'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml, text/html;q=0.8, */*;q=0.5' }, redirect: 'follow', signal: ctrl.signal });
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return await r.text();
    } finally { clearTimeout(t); }
}
// Gdy strona nie ma znanego adresu RSS, szukamy go w <link rel="alternate"> na stronie głównej.
async function znajdzKanal(strona) {
    const html = await pobierz(strona);
    const m = html.match(/<link[^>]+type=["']application\/(?:rss|atom)\+xml["'][^>]*>/i);
    if (!m) return null;
    const h = m[0].match(/href=["']([^"']+)["']/i);
    return h ? bezpiecznyLink(h[1], strona) : null;
}
async function artykulyZe(zrodlo) {
    let xml = null, blad = null;
    try { xml = await pobierz(zrodlo.rss); if (!/<(rss|feed|rdf:RDF)[\s>]/i.test(xml)) throw new Error('to nie jest kanał RSS'); }
    catch (e) { blad = e; xml = null; }
    if (!xml && zrodlo.strona) {
        try { const k = await znajdzKanal(zrodlo.strona); if (k) { xml = await pobierz(k); console.log(`  ${zrodlo.nazwa}: znaleziono kanał ${k}`); } }
        catch (e) { blad = e; }
    }
    if (!xml) { console.log(`  ${zrodlo.nazwa}: brak artykułów (${blad ? blad.message : 'nie znaleziono kanału'})`); return []; }
    const lista = parsujKanal(xml, zrodlo).sort((a, b) => b.czas - a.czas);
    console.log(`  ${zrodlo.nazwa}: ${lista.length} artykułów w kanale`);
    return lista.filter(a => !/\/swiat\//i.test(a.link)).map(a => ({ ...a, wstep: zrodlo.tylkoTytul ? '' : a.wstep, zrodlo: zrodlo.nazwa, jezyk: zrodlo.jezyk || 'pl' }));
}

async function main() {
    const dzis = dataWarszawa();
    const obecne = czytajJson(PLIK_DZIS, null);
    if (obecne && obecne.data === dzis && process.env.WYMUS !== 'true') { console.log(`Wydanie z ${dzis} już wydrukowane – nic do zrobienia.`); return; }
    const cfg = czytajJson(PLIK_ZRODLA, { zrodla: [] });
    const ile = Math.max(1, Math.min(12, Number(cfg.artykulowDziennie) || 6));
    const historia = czytajJson(PLIK_HISTORIA, { linki: [] });
    const juz = new Set(historia.linki || []);
    const tydzien = Date.now() - 10 * 864e5;

    const glowne = (cfg.zrodla || []).filter(z => !z.zapasowe), zapas = (cfg.zrodla || []).filter(z => z.zapasowe);
    console.log('Drukarnia: pobieram kanały...');
    const kolejki = [];
    for (const z of glowne) kolejki.push(await artykulyZe(z));
    // zapasowe źródło tylko wtedy, gdy któreś główne nic nie dało
    if (kolejki.some(k => !k.length)) for (const z of zapas) kolejki.push(await artykulyZe(z));
    // nowe (nieużyte, z ostatnich dni) na początek; gdy brak nowych – starsze nieużyte
    const pule = kolejki.filter(k => k.length).map(k => {
        const nieuzyte = k.filter(a => !juz.has(a.link));
        return [...nieuzyte.filter(a => !a.czas || a.czas >= tydzien), ...nieuzyte.filter(a => a.czas && a.czas < tydzien)];
    }).filter(k => k.length);
    const wybrane = [];
    for (let runda = 0; wybrane.length < ile && pule.some(p => p.length); runda++) {
        for (const p of pule) { if (wybrane.length >= ile) break; const a = p.shift(); if (a && !wybrane.some(w => w.link === a.link)) wybrane.push(a); }
    }
    if (!wybrane.length) {
        console.log('Żadne źródło nie dało nowych artykułów – zostaje poprzednie wydanie.');
        if (obecne) return;
    }
    const wydanie = {
        data: dzis,
        wydrukowano: new Date().toISOString(),
        artykuly: wybrane.map(a => ({
            id: crypto.createHash('sha1').update(a.link).digest('hex').slice(0, 12),
            tytul: a.tytul, wstep: a.wstep, link: a.link, zrodlo: a.zrodlo, jezyk: a.jezyk,
            opublikowano: a.czas ? new Date(a.czas).toISOString() : null
        }))
    };
    fs.writeFileSync(PLIK_DZIS, JSON.stringify(wydanie, null, 2) + '\n');
    historia.linki = [...wybrane.map(a => a.link), ...(historia.linki || [])].slice(0, MAKS_HISTORIA);
    fs.writeFileSync(PLIK_HISTORIA, JSON.stringify(historia, null, 2) + '\n');
    console.log(`Wydrukowano ${wydanie.artykuly.length} artykułów na ${dzis}.`);
}

if (require.main === module) main().catch(e => { console.error('Drukarnia stanęła:', e); process.exit(1); });
module.exports = { parsujKanal, czystyTekst, skroc };
