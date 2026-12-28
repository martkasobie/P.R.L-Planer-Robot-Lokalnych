# P.R.L. na Androida

Aplikacja pokazuje tę samą stronę, która leży w katalogu głównym repozytorium. Wygląd i funkcje poprawia się więc
tak jak zawsze: w `index.html`, `dodatki.js` i `moduly.js`. Tutaj jest tylko to, co należy do telefonu.

| Co | Gdzie |
|---|---|
| Składanie strony w paczkę bez internetu | `zloz.mjs` |
| Mostek strona – telefon, strona „Telefon” | `web/natywne.js`, `web/natywne.css` |
| Minutnik, skupienie, dzwonek | `android/.../Minutnik.java` |
| Widżety | `android/.../Widzet*.java`, `res/layout/widzet_*.xml` |
| Próby na emulatorze | `proby/proba.mjs` |

## Jak zmiana trafia na telefon

Po scaleniu na `main` GitHub (Actions → „Aplikacja na telefon”) składa paczkę i wystawia ją w wydaniu „aplikacja”.
Telefon sprawdza to przy otwarciu, pobiera w tle i włącza przy następnym uruchomieniu. Jeśli nowa wersja się nie
uruchomi, telefon sam wraca do poprzedniej.

Nowy plik APK jest potrzebny tylko po zmianach w `android/` i po dodaniu wtyczki. Jeżeli strona zaczyna wymagać
nowego kodu natywnego, trzeba podnieść `INTERFEJS` w `zloz.mjs` i w `TelefonPlugin.java`. Starsze aplikacje nie
pobiorą wtedy paczki, której by nie obsłużyły, tylko poproszą o nowy APK.

## Klucz podpisu

Właściwy APK (`PRL.apk`) powstaje dopiero, gdy w Settings → Secrets and variables → Actions są trzy sekrety:

- `PRL_KLUCZ` – plik klucza zapisany jako tekst (base64)
- `PRL_KLUCZ_HASLO` – hasło
- `PRL_KLUCZ_ALIAS` – nazwa klucza (alias)

Plik klucza trzeba trzymać także u siebie. Bez niego nie da się wgrać nowej wersji na zainstalowaną.
`android/proba.keystore` jest jawny celowo: podpisuje tylko „P.R.L. próba”, osobną aplikację do prób.
