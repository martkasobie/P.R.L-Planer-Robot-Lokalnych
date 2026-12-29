# Widżety: wybór właścicielki (29.12.2026)

Style ogólne (już w aplikacji próbnej, można mieszać między widżetami):
3 Maszynopis z kalką, 6 Kwity i bilety, 10 Szafa kartotekowa, 10A Drewniana szuflada.

Dodatkowe wyglądy TYLKO dla widżetu Dyscyplina (wybrane, jeszcze NIE wbudowane):

| Nr | Nazwa | Kiedy minutnik stoi | Kiedy odlicza |
|----|-------|---------------------|---------------|
| B2 | Radiobudzik | aktualna godzina, na skali godziny nawyków | odliczanie |
| B5 | Świecące cyfry (bez drzemki, tylko START i STOP) | aktualna godzina | odliczanie |
| K2 | Minutnik jajko na obrusie w kratę | aktualna godzina, jajko na 0 | odliczanie, jajko na pozostałych minutach |
| K4 | Minutnik stołowy, pistacjowy | aktualna godzina, wskazówka na 0 | odliczanie, czerwony łuk i wskazówka |
| N2 | Budzik podróżny w skórzanym etui | tarcza z godziną, nastawiony czas przygaszony | tarcza z godziną, odliczanie w okienku |

Odrzucone: B1, B3, B4, B6, B7, B8, N1, N3, K1, K3.

## Dodatkowe wyglądy TYLKO dla widżetu Meldunek dnia (wybrane, jeszcze NIE wbudowane)

| Nr | Nazwa | Szczegóły |
|----|-------|-----------|
| D3 | Tablica odjazdów | czerwień aplikacji zamiast żółtego, lekko (ok. 10%) postarzony zegar z prawdziwą godziną, mały okrągły przycisk |
| D4b | Telewizor | czarny plastik, mały prostokątny czerwony klawisz; pusta kolejka = obraz kontrolny |

Nie wybrane: D1 kasownik, D2 gazetka ścienna, D4a telewizor szary. Podgląd: `meldunek-wybrane.webp`, rysunki: `meld.py`.

## Podgląd i pliki Dyscypliny

Podgląd: `wybrane.webp`. Rysunki: `bud.py` (B2, baza B5), `bud2.py` (B5), `mech.py` (K2, K4, N2), całość składa `wybrane.py`.
Czcionki do podglądu: @fontsource/roboto, roboto-condensed, roboto-mono, oswald.

## Strona Dziś: okienko „Fotografia” (wybrane, jeszcze NIE wbudowane)

A1: samo zdjęcie w kremowej ramce (zamiast szarej kartki ze spinaczem), przypięte agrafką na skos z lewej u góry.
Agrafka metalowa, stonowana, z lekką rdzą. Kod: `agrafka2.py` (funkcja `agr`), ramka: `CSSA` w `agrafka.py`.
W nocy ramka ma być w ciepłej ciemnej szarości. Do ustalenia: zdjęcie czarno-białe czy w kolorze.
Odrzucone: legitymacja, album, klisza, przepustki.
