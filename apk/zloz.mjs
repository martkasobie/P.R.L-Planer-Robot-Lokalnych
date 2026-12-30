// Składa stronę z katalogu głównego w paczkę dla aplikacji (apk/www), działającą bez internetu:
// gotowe style zamiast generatora Tailwind, czcionki i biblioteki z dysku, do tego mostek z telefonem (web/natywne.js).
import { execFileSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { build } from 'esbuild';

const TU = dirname(fileURLToPath(import.meta.url)), GLOWNY = join(TU, '..'), WWW = join(TU, 'www'), NM = join(TU, 'node_modules');
const SIEC = 'https://martkasobie.github.io/P.R.L-Planer-Robot-Lokalnych/';
export const INTERFEJS = 3; // podnieść razem z TelefonPlugin.INTERFEJS, gdy strona zaczyna wymagać nowego kodu natywnego
const numer = Number(process.env.PRL_NUMER || 0);
const wydanie = readFileSync(join(GLOWNY, 'sw.js'), 'utf8').match(/SW_VERSION = '([^']+)'/)[1];

rmSync(WWW, { recursive: true, force: true }); mkdirSync(join(WWW, 'czcionki'), { recursive: true });
let html = readFileSync(join(GLOWNY, 'index.html'), 'utf8');
const zamien = (wzor, na) => { const n = html.match(new RegExp(wzor.source, wzor.flags.replace('g', '') + 'g'))?.length; if (n !== 1) throw new Error(`Oczekiwano jednego trafienia, jest ${n || 0}: ${wzor}`); html = html.replace(wzor, () => na); };

// --- czcionki
let css = '';
for (const [rodzina, kat, grubosci] of [['Courier Prime', 'courier-prime', [400, 700]], ['Oswald', 'oswald', [500, 700]], ['Special Elite', 'special-elite', [400]], ['Rye', 'rye', [400]], ['VT323', 'vt323', [400]], ['Abril Fatface', 'abril-fatface', [400]], ['Old Standard TT', 'old-standard-tt', [400, 700]], ['Cedarville Cursive', 'cedarville-cursive', [400]]])
    for (const g of grubosci) for (const [zb, zakres] of [['latin-ext', 'U+0100-02FF,U+1E00-1EFF,U+2C60-2C7F'], ['latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215']]) {
        const plik = `${kat}-${zb}-${g}-normal.woff2`, zr = join(NM, '@fontsource', kat, 'files', plik);
        if (!existsSync(zr)) continue;
        cpSync(zr, join(WWW, 'czcionki', plik));
        css += `@font-face{font-family:'${rodzina}';font-weight:${g};font-display:block;src:url(czcionki/${plik}) format('woff2');unicode-range:${zakres}}\n`;
    }
writeFileSync(join(WWW, 'czcionki.css'), css);

// --- style Tailwind policzone z góry
const dane = join(TU, '.tw'); mkdirSync(dane, { recursive: true });
writeFileSync(join(dane, 'c.cjs'), `module.exports={content:${JSON.stringify(['index.html', 'dodatki.js', 'moduly.js'].map(f => join(GLOWNY, f)))},future:{hoverOnlyWhenSupported:true}}`);
writeFileSync(join(dane, 'w.css'), '@tailwind base;@tailwind components;@tailwind utilities;');
execFileSync(process.execPath, [join(NM, 'tailwindcss/lib/cli.js'), '-c', join(dane, 'c.cjs'), '-i', join(dane, 'w.css'), '-o', join(WWW, 'tw.css'), '--minify'], { stdio: ['ignore', 'ignore', 'inherit'] });

// --- mostek z telefonem
await build({ entryPoints: [join(TU, 'web/natywne.js')], bundle: true, minify: true, format: 'iife', target: 'chrome100', outfile: join(WWW, 'natywne.js') });
cpSync(join(TU, 'web/natywne.css'), join(WWW, 'natywne.css'));
cpSync(join(TU, 'web/widzety'), join(WWW, 'widzety'), { recursive: true });

// --- strona
zamien(/<script src="https:\/\/cdn\.tailwindcss\.com"><\/script>\s*<script>\s*tailwind\.config[\s\S]*?<\/script>/, '');
zamien(/<script src="https:\/\/cdnjs[^"]*html2canvas[^"]*"><\/script>/, '<script src="html2canvas.min.js"></script>');
zamien(/<link rel="preconnect" href="https:\/\/fonts\.googleapis\.com">\s*<link rel="preconnect"[^>]*>\s*<link href="https:\/\/fonts\.googleapis[^>]*>/, '<link rel="stylesheet" href="czcionki.css">');
zamien(/<link rel="manifest"[^>]*>/, '');
zamien(/if \('serviceWorker' in navigator\) \{ navigator\.serviceWorker\.register\([^\n]*\n/, '\n');
zamien(/<script type="module">[\s\S]*?firebase-messaging\.js[\s\S]*?<\/script>/, ''); // powiadomienia przeglądarki zastępuje telefon
zamien(/<script src="dodatki\.js"><\/script>/, `<script>window.PRL_NATYWNA=${JSON.stringify({ wydanie, numer, interfejs: INTERFEJS })};window.PRL_SIEC=${JSON.stringify(SIEC)};</script>\n    <script src="dodatki.js"></script>`);
zamien(/<script src="moduly\.js"><\/script>/, '<script src="moduly.js"></script>\n    <script src="natywne.js"></script>');
zamien(/<\/head>/, '<link rel="stylesheet" href="tw.css"><link rel="stylesheet" href="natywne.css">\n</head>');
writeFileSync(join(WWW, 'index.html'), html);
cpSync(join(NM, 'html2canvas/dist/html2canvas.min.js'), join(WWW, 'html2canvas.min.js'));
for (const f of ['dodatki.js', 'moduly.js', 'wyglady.css']) cpSync(join(GLOWNY, f), join(WWW, f));
cpSync(join(GLOWNY, 'grafika'), join(WWW, 'grafika'), { recursive: true });
const tresc = ['index.html', 'dodatki.js', 'moduly.js'].map(f => readFileSync(join(GLOWNY, f), 'utf8')).join('');
for (const f of readdirSync(GLOWNY)) if (/\.(png|jpe?g|webp|svg|mp3)$/i.test(f) && tresc.includes(f)) cpSync(join(GLOWNY, f), join(WWW, f));
if (/(?:src|href)="https?:\/\/[^"]+\.(?:js|css)/.test(html)) throw new Error('Paczka wciąż wczytuje coś z sieci.');
console.log(`Paczka gotowa: wydanie ${wydanie}, numer ${numer}, interfejs ${INTERFEJS}.`);
