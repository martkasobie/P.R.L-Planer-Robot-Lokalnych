# P.R.L. na Androida

Aplikacja pokazuje tę samą stronę, która leży w katalogu głównym repozytorium. Wygląd i funkcje poprawia się więc
tak jak zawsze: w `index.html`, `dodatki.js` i `moduly.js`. Tutaj jest tylko to, co należy do telefonu.

| Co | Gdzie |
|---|---|
| Składanie strony w paczkę bez internetu | `zloz.mjs` |
| Mostek strona – telefon, strona „Telefon” | `web/natywne.js`, `web/natywne.css` |
| Minutnik, alarm, wyciszenie | `android/.../Minutnik.java` |
| Pełne skupienie: tykanie i blokada innych aplikacji | `android/.../Skupienie.java` |
| Widżety | `android/.../Widzet*.java`, `res/layout/widzet_*.xml` |
| Próby na emulatorze | `proby/proba.mjs` |

## Jak zmiana trafia na telefon

Po scaleniu na `main` GitHub (Actions → „Aplikacja na telefon”) składa paczkę i wystawia ją w wydaniu „aplikacja”.
Telefon sprawdza to przy otwarciu, pobiera w tle i włącza przy następnym uruchomieniu. Jeśli nowa wersja się nie
uruchomi, telefon sam wraca do poprzedniej.

Nowy plik APK jest potrzebny tylko po zmianach w `android/` i po dodaniu wtyczki. Jeżeli strona zaczyna wymagać
nowego kodu natywnego, trzeba podnieść `INTERFEJS` w `zloz.mjs` i w `TelefonPlugin.java`. Starsze aplikacje nie
pobiorą wtedy paczki, której by nie obsłużyły, tylko poproszą o nowy APK.

## Klucz podpisu i Google Play

Właściwa aplikacja ma nazwę pakietu dotychczasowej aplikacji ze sklepu: `com.martkasobie.planerrobtlokalnych`.
Sklep przyjmie ją jako aktualizację tylko wtedy, gdy jest podpisana tym samym kluczem przesyłania i ma wyższy numer
wersji (`versionCode`, tu 1000 + numer budowy).

Pliki powstają na `main`, gdy w Settings → Secrets and variables → Actions są trzy sekrety:

- `PRL_KLUCZ` – plik `signing.keystore` zapisany jako tekst (base64)
- `PRL_KLUCZ_HASLO` – hasło klucza
- `PRL_KLUCZ_ALIAS` – alias klucza

W wydaniu „aplikacja” pojawią się wtedy `PRL-google-play.aab` (do Konsoli Google Play) i `PRL.apk`.
Pliku klucza i hasła nie wolno zapisywać w repozytorium: jest publiczne. `android/proba.keystore` jest jawny celowo,
bo podpisuje tylko „P.R.L. próba”, osobną aplikację do prób.

## Tła widżetów

Obrazy w `android/app/src/main/res/drawable-nodpi/w_*.webp` i opis napisów `assets/widzety.json` powstają razem.
Napisy, daty i cyfry rysuje `Rysownik.java`.
