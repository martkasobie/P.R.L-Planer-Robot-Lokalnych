# Widżety: wybór właścicielki (29.12.2026)

Style ogólne (już w aplikacji próbnej, można mieszać między widżetami):
3 Maszynopis z kalką, 6 Kwity i bilety, 10 Szafa kartotekowa, 10A Drewniana szuflada.

Dodatkowe wyglądy TYLKO dla widżetu Dyscyplina (wybrane, wbudowane):

| Nr | Nazwa | Kiedy minutnik stoi | Kiedy odlicza |
|----|-------|---------------------|---------------|
| B2 | Radiobudzik | aktualna godzina, na skali godziny nawyków | odliczanie |
| B5 | Świecące cyfry (bez drzemki, tylko START i STOP) | aktualna godzina | odliczanie |
| K2 | Minutnik jajko na obrusie w kratę | aktualna godzina, jajko na 0 | odliczanie, jajko na pozostałych minutach |
| K4 | Minutnik stołowy, pistacjowy | aktualna godzina, wskazówka na 0 | odliczanie, czerwony łuk i wskazówka |
| N2 | Zegarek w etui: kwadratowy, jasna kremowa tarcza, srebrna plecionka, przetarta skóra; po prawej kartka w kratkę pisana czarnym długopisem, nazwa nawyku czerwonym, wszystko lekko przetarte (31.12, zamiast budzika podróżnego) | zegarek z godziną, nastawiony czas | zegarek z godziną, odliczanie zakreślone długopisem |

Odrzucone: B1, B3, B4, B6, B7, B8, N1, N3, K1, K3.

## Dodatkowe wyglądy TYLKO dla widżetu Meldunek dnia (wybrane, wbudowane)

| Nr | Nazwa | Szczegóły |
|----|-------|-----------|
| D3 | Tablica odjazdów | czerwień aplikacji zamiast żółtego, lekko (ok. 10%) postarzony zegar z prawdziwą godziną, mały okrągły przycisk |
| D4b | Telewizor | czarny plastik, mały prostokątny czerwony klawisz; pusta kolejka = obraz kontrolny |

Nie wybrane: D1 kasownik, D2 gazetka ścienna, D4a telewizor szary. Podgląd: `meldunek-wybrane.webp`, rysunki: `meld.py`.

## Podgląd i pliki Dyscypliny

Podgląd: `wybrane.webp`. Rysunki: `bud.py` (B2, baza B5), `bud2.py` (B5), `mech.py` (K2, K4, N2), całość składa `wybrane.py`.
Czcionki do podglądu: @fontsource/roboto, roboto-condensed, roboto-mono, oswald.

## Strona Dziś: okienko „Fotografia” (wybrane, wbudowane)

Z1: zwykła kartka w jednym kolorze, trochę jaśniejsza od oryginału (#e3dbce), ciepły szary brzeg zamiast niebieskawego.
Spinacz jak w oryginale (jeden ciemnoszary kolor #59534b), ale mniejszy, przy lewym brzegu; dolny łuk zaczyna się dwoma końcami
równo na górnej krawędzi zdjęcia, górny łuk wystaje nad zdjęcie i kończy się na tej samej krawędzi.
Zdjęcie wypełnia całą kartkę i zostaje w swoich kolorach. W nocy kartka w ciepłej ciemnej szarości.
Kod: `spin.py` (funkcja `spin`), style `CSSJ` w `agrafka3.py`.
Odrzucone: legitymacja, album, klisza, przepustki, agrafki, spinacz z konturem (Z2).

## Przegląd Poranny (wybrane, wbudowane)

H1 (`gaz2.py`, funkcja `h1`): układ gazety zakładowej (G3), tytuł w jednej linii krojem Abril Fatface z G4, czerwony, prosto na papierze,
pod nim podwójna kreska; tytuł artykułu gruby (Oswald), hasło dnia na czarnym polu, ramki „Plan dnia” i „W numerze”.
Długie tytuły: zmniejszać litery. Ilustracje rastrowe z puli dobieranej do tematu (artykuły przychodzą bez zdjęć).
Portfel, paragon z kiosku, pieczątka po prawej i ośle ucho zostają bez zmian.

## Tablica ogłoszeń na stronie Dziś (wybrane, wbudowane)

T5 z CZARNĄ szarfą (`tab2.py`): szarfa #1f1b18, duże „TABLICA OGŁOSZEŃ” i małe „przypięte akta” (bez nawiasu), kropki rosnące ku dołowi jak raster,
podwójna czarna ramka jak z druku. Podpowiedź na pustej tablicy na karteczce. Kartki z pinezkami bez zmian, poza kolorami:
kreska pod tytułem niebieskawa -> szarobrązowa, papier #dce0d9 -> jasny oliwkowy.

## Kartka zaopatrzenia (wybrane, wbudowane)

C1 Miodowa (`kart.py`, zestaw 'C1'): papier #d3a85f, druk #5a1a12, środek #ecd6a4, zdobyte odcinki wypełnione #5a1a12 z napisem #f3e2ba,
puste odcinki #8a5f2c. Rysunek, zagięcia, włókna i wycięcia bez zmian. Noc: te same kolory przyciemnione.

## Dyscyplina: Plan nawyków (wybrane 29.12.2026, wbudowane)

V1 Miodowe (`nawyk4.py`, zestaw 'V1'): jeden wspólny minutnik w cienkim pasku (minuty #d9ad62 / #2a160c, sekundy #5a1a12 / #f3e2ba),
jeden przycisk START -> STOP, pod nim zwykła lista BEZ kratek. Po pełnym czasie nawyk zalicza się sam (także przy zamkniętej aplikacji),
pokazuje „wykonane GG:MM” i do minutnika wskakuje następny. Stuknięcie w nazwę wybiera nawyk; „Zmień” i „Usuń” schowane.
Nowy nawyk po zatwierdzeniu wniosku = zwykły wiersz, od razu wybrany. Formularz „Wniosek o nawyk” zostaje bez zmian.
Zły dzień, budzik, cofanie i opcja skupienia muszą zostać.
USTALONE 30.12.2026 (zaakceptowane przez właścicielkę):
1. STOP przed czasem, ale po wpisanym minimum: nawyk się zalicza (z faktyczną liczbą minut).
2. „Zaliczam bez minutnika” schowane po stuknięciu w nazwę, obok „Zmień” i „Usuń”.

## Strona Dziś: przycisk „Notatnik archiwalny” (wybrane 30.12.2026, wbudowane)

6G (`notat6.py`, funkcja `g`): wysunięta metalowa szuflada (stary cynk, długi uchwyt), na froncie dotychczasowa tabliczka wycięta
z czarnego tła (`no_wyc.webp`). Pięć przybrudzonych beżowych teczek A–D, E–K, L–O (pusta), P–S, T–Ż, lekko przechylonych w lewo i w prawo,
kartki wystają tylko odrobinę. BEZ czerwieni, różu, zieleni i spinacza. W nocy całość lekko przyciemniona.
Cały obrazek jest przyciskiem i otwiera notatnik jak dotąd.
Bez odpowiedzi: ruch akt po naciśnięciu; zmiana różowawych czerwonych napisów w nocy (#e0837b) na ceglaste (#c9694f).

## Kuchnia: zeszyt z przepisami (wybrane 30.12.2026, wbudowane)

P1 Zeszyt w kratkę (`przepisy.py`: b1 otwarty przepis, c1 zapisywanie): przepis otwiera się do CZYTANIA, kartki w bok, zakładki Zupy/Obiady/Ciasta/Inne,
„Do zakupów”, „Na obiad”, „Zmień”. Zapisywanie wprost na stronie, aplikacja sama rozpoznaje składniki i sposób; „Wklej tekst”.
OKŁADKA WYBRANA: 3B (`okladki2.py`, funkcja `r2`): haft krzyżykowy na lnie, brązowy grzbiet z lewej, naklejka „Zeszyt z przepisami” pisana ciemnym długopisem (Cedarville Cursive), „zupy, obiady, ciasta”.
Bez odpowiedzi: przeliczanie porcji. Istniejące przepisy muszą przejść do nowego układu.

## Kalendarz: 20F Wydzieranka ze skrawków (zima wybrana 30.12)

Zastępuje wyrywaną kartkę (zdzierak); wszystkie funkcje zostają: wezwania dziś, najbliższe święto, wschód i zachód, dzień roku, strzałki, przesuwanie, wpisy, ołówkowe kółko na dziś.
- Obrazek nad kalendarzem zmienia się sam z porą roku: zima XII–II, wiosna III–V, lato VI–VIII, jesień IX–XI (zakres miesięcy to moja propozycja).
- ZIMA WYBRANA: bałwanek i sanki (`kalend6.py`, funkcja `zima`, rysunek bez zmian z `kalend5.py` rF).
- Liczba dnia ułożona z dużych kawałków papieru (`cyfry`, po jednym papierku na odcinek), na gładkiej karteczce. Nie z drobnych skrawków ani kredki.
- Nazwa miesiąca i dni tygodnia zwykłą prostą czcionką (Oswald, jak w reszcie aplikacji).
- Święta na miodowym tle, bez różu; wpisy #d1d5db.
- LATO WYBRANE: L2, pranie między dwoma słonecznikami, słoneczniki BEZ buzi, sam środek z pestek (`kalend7.py`, funkcja `l2n`).
- WIOSNA WYBRANA: B5, bociany w jeziorku, pałki wodne i żabka na liściu (`kalend8.py`, funkcja `b5`).
- CAŁOŚĆ w aplikacji (dzień i noc): `kalapp.py`, wstawia obrazek, dzień tygodnia z datą, pasek miesiąca, siatkę i pola z informacjami pod spodem do prawdziwego `#calendar-swipe-zone`; wpis jako etykieta #d1d5db (nie całe pole), w nocy szara, święta w dwóch linijkach, taśma w rogach.
- JESIEŃ WYBRANA: J1, jeżyk z jabłkiem, muchomory i spadające liście (`kalend6.py`, funkcja `j1`); przyjęta razem z całością 30.12.

## Widżety kalendarza (wybrane 30.12.2026, wbudowane)

Wszystkie TRZY, z wydzieranką zmieniającą się z porą roku. Obrazek zawsze CAŁY, bez ucinania (cały bałwanek z sankami, oba bociany).
- KW1 Dzisiaj, 2x2 (`kalwid2.py`, `kw1b`): obrazek, pod nim liczba dnia, dzień tygodnia, liczba wezwań i pierwsze z nich.
- KW2 Najbliższe dni, 4x2 (`kalwid2.py`, `kw2b`): po lewej obrazek i data, po prawej trzy najbliższe wpisy i święta, wschód, zachód.
- KW3 Cały miesiąc, 4x4 (`kalwid.py`, `kw3`): obrazek, data, miesiąc z wpisami, świętami i ołówkowym kółkiem; strzałki zmieniają miesiąc.
Stuknięcie otwiera kalendarz, w KW3 stuknięcie w dzień otwiera ten dzień. Zmiana daty i obrazka sama po północy.

## Poprawki działania z 30.12.2026 (wbudowane na gałęzi natywna, wydanie v177)

- Widżety BEZ trybu nocnego. Widżet Jadłospis usunięty. Wybór wyglądu z podglądem wszystkich i dużym podglądem.
- Pełne skupienie: blokada innych aplikacji, tykanie wskazówek także przy zgaszonym ekranie, po czasie alarm i samo zaliczenie nawyku.
- Bez okien „zapisano notatkę” i „za mało czasu”. Gotowanie na tydzień usunięte. Jadłospis bez wymuszonych wielkich liter.
- Ikona w całości z ramką, bez ikony przy otwieraniu, skróty po przytrzymaniu ikony, naprawiony pasek komunikatów na dole.

## Wbudowanie (31.12.2026, po udanej próbie poprawek działania)

- Strona: `wyglady.css`, `grafika/`; eksport grafiki: `eksp_kal.py`, `eksp_dzis.py`, `eksp_okl.py`.
- Widżety: `eksport2.py` robi tła i opisy B2, B5, K2, K4, N2, D3, D4b i KW1-KW3 (w kodzie `kal1`-`kal3`). NIE uruchamiać całego `eksport.py`: odtwarza usunięty jadłospis.
- `podglad-java/`: rysowanie widżetów prawdziwym kodem Javy bez telefonu (atrapy klas Androida). Ruchomych części ekranu głównego nie sprawdza, od tego jest emulator.
- Czerwienie w trybie nocnym strony zmienione z różowawych na ceglaste (#cc6f54), z inicjatywy Claude; do potwierdzenia.

## Następne kroki

Próba na emulatorze z nowymi wyglądami, potem próbna aplikacja dla właścicielki.
Czeka też pytanie o przeniesienie danych ze starej aplikacji do nowej przy pierwszym uruchomieniu.

## Skupienie i zgody (decyzja z 31.12.2026)

- Żadna zgoda nie jest obowiązkowa. Bez zgód działa sam minutnik: odlicza, dzwoni w kółko i zalicza nawyk.
- Blokada innych aplikacji tylko dla chętnych (Dane o użyciu + Wyświetlanie nad innymi). Przypięcia ekranu nie robimy.
- Podziałka jajka (K2) i wskazówka minutnika stołowego (K4) przesuwają się co 15 sekund.

## Ikona aplikacji (decyzja z 31.12.2026)

- Zwykła: wariant A, cała ikona z beżową ramką, wypełnia całe widoczne pole. Okrągła (`roundIcon`): wariant B, bez ramki. Skrypt: `projekty/ikona/ikona.py`.

## Przegląd Poranny na stronie Dziś (decyzja z 31.12.2026)

- Gazeta złożona na pół, uchylona; pod spodem przygaszony pasek krzyżówki; nagłówek podkreślony czerwonym ołówkiem. Bez herbaty, śladu po szklance, kółka i klamry. Wbudowane w `renderGazetaSkrot` i `wyglady.css` (.gs-*). Róg zagina się dopiero po przeczytaniu, bez pieczątki.
- N2 robi `zegarek.py` (rysunki: `etui.py`, `zeszyt.py`, `zeszyt2.py`, `zeszyt3.py`). Pismo na kartce to `dlugopis.ttf` (Grape Nuts), a odliczane cyfry rysuje telefon systemowym pismem odręcznym `casual`. Szkło i przetarcia (`w_n2_n`) leżą nad wskazówkami i cyframi.
- 31.12: N2 zaakceptowany (wskazówki mają chodzić z czasem). Kwity i bilety: plus jest w złym miejscu, pokazane 3 nowe komplety z `kwity.py` (1 kwit bagażowy i bilet kolejowy, 2 rachunek z baru i bilet do kina, 3 telegram i pasek biletów autobusowych).
- 31.12: Meldunek „kwity” = TELEGRAM A (`telegram4.py`, `w4()`): kolor kwitu bagażowego, ramka, naklejone paski z urwanymi końcami, odcinek z datą, bez trąbki, bez ołówka i bez stempla; mały plus w kółku i słowo „dopisz” czerwonym ołówkiem w prawym dolnym rogu, pole dotyku obejmuje oba. Do pary na Dyscyplinę pasek biletów w tym samym kolorze (`telegram.py`, `pasek`).
- Telegram i bilety wbudowane 31.12: tła, taśmę i opis robi `telegram_eksport.py`. Dyscyplina „kwity” ma teraz okienko cyfr (`widzet_okienko`), a dziurki w skasowanym bilecie wycina `Rysunki.dziurki`.
- Przycisku szuflady na stronie Dziś NIE ruszać; zmienia się tylko wygląd Notatnika po wejściu (`archiwum.py`, 5 pomysłów).
- Notatnik: 5 pomysłów z `archiwum2.py` odrzucone jako zbyt wymyślne. Ma zostać układ taki jak jest; 3 proste wersje kolorów i papieru w `projekty/notatnik/arv.py` (A ciepły papier, B druk urzędowy, C karton teczki).
- 31.12: Notatnik = wydanie 3 (`projekty/notatnik/arx.py`), kolory A: podgląd treści pod tytułem, czerwona zakładka TYLKO przy ważnych (bez zarysu przy reszcie). Do wyboru: papier do pisania i wygląd czytania (`ary.py`).
- 31.12 (późny wieczór), wbudowane:
  - Widżety usunięte: maszynopis z kalką, szafa kartotekowa i drewniana szuflada (Meldunek i Dyscyplina) oraz kwity i bilety w Dyscyplinie. Zostają: Meldunek telegram, tablica odjazdów, telewizor; Dyscyplina radiobudzik, świecące cyfry, jajko, minutnik stołowy, zegarek w etui. Kto miał usunięty wygląd, dostaje telegram albo zegarek.
  - Menu „Telefon” nazywa się „Ustawienia i widżety”.
  - Alarm minutnika dzwoni zawsze z usługi na głośności budzika, najmniej 70%, także przy wyciszonym telefonie; po alarmie głośność wraca.
  - Notatnik: spis z podglądem treści i czerwoną zakładką tylko przy ważnych, pisanie na grubej czerpanej kartce (papier 4, wybór domyślny Claude), czytanie jako PLIK KARTEK (E) ze strzałkami. Kwadraciki dopiero po „Zniszcz”.
  - Samokrytyka: wersja 1, bez ramek. Okno „Ważne odcinki”: gładkie, ciemniejsze (#d9caa8), z bordowym paskiem.
  - Dziś: bez przycisku „Noc” (zostaje ikona księżyca), „Dokument ścisłego zarachowania” i „Radiowęzeł” jednej szerokości, zdjęcie do 1100 px.
- Pisanie w notatniku: nr 2, ta sama kartka co przy czytaniu, w linie. Dokument ścisłego zarachowania: przekrzywiona, lekko starta pieczątka.
- Papier w notatniku archiwalnym (pisanie i czytanie): nr 1, gładki maszynowy. Gazeta: na Dziś zmięta i wyprostowana (najjaśniejszy szary, nr 2), po otwarciu gładka.
- Dźwięki Dyscypliny zależą od wybranego widżetu (pliki z projekty/dzwieki/urzadzenia.py): jajko = tykanie b5-t3 (licznik impulsów), alarm k2-a1 (krótkie „trrryng”); minutnik stołowy = n2-t2 (sekundnik raz na sekundę), k4-a1 (długi dzwonek); zegarek w etui = b5-t2 (pstryk przekaźnika), n2-a2 (cztery dzwoneczki); radiobudzik = b2-t3 (tik i buczenie radia), b2-a3 (sygnał czasu); świecące cyfry = b5-t1 (cichy pik), b5-a1 (podwójny sygnał). Tykanie do włączenia/wyłączenia, alarm zawsze.
