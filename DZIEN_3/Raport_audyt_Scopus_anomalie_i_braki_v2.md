# Audyt jakości danych bibliometrycznych Scopus
## Anomalie, braki danych, wartości zerowe i ich znaczenie naukowe

**Raport analityczno-metodologiczny | wersja 2 (poprawiona), 10 grudnia 2026 r.**  
**Źródło:** eksport Scopus z 9 grudnia 2026 r. (`export_a93d3fae-2d76-4b6e-b823-4d3815f08d35_2026-12-09T113900.987400583.csv`, w archiwum ZIP).  
**Metoda:** obliczenia Python/pandas na pełnym zbiorze; analiza merytoryczna wybranych tytułów i abstraktów. Dane źródłowe pozostawiono bez zmian. Wszystkie liczby tej wersji odtwarza skrypt `audyt_scopus_v2.py`.

## Zmiany względem wersji 1

Wersję 1 zweryfikowano niezależnie na surowym eksporcie. Wszystkie zliczenia i statystyki opisowe wersji 1 były poprawne, podobnie jak flagi w obu plikach CSV. Błędy dotyczyły interpretacji, klasyfikacji i pominiętych zmiennych.

| Nr | Sekcja | Błąd w wersji 1 | Poprawka |
| --- | --- | --- | --- |
| 1 | 4.1, 2.3 | Braki `Index Keywords` przypisano typowi dokumentu. | Decyduje źródło (czasopismo lub seria): reguła „źródło” trafnie przewiduje brak w 99,11% rekordów, reguła „typ dokumentu” w 78,57%. Filtr usuwa całe czasopisma, nie przypadkowe rekordy. |
| 2 | 5 | Tożsamość dwóch rekordów *Quantifying…* uznano za nierozstrzygalną bez weryfikacji. | Ten sam tom 9, zeszyt 12, strony 2599–2609. To techniczny duplikat; rekord A ma tylko pierwszego autora. |
| 3 | 10 | 11 grup powtórzonych tytułów potraktowano jednakowo; nie sprawdzono stron, autorów ani źródeł. Bez normalizacji tytułów pominięto dwie grupy. | 13 grup sklasyfikowano: 5 technicznych duplikatów, 1 prawdopodobny, 1 do pilnej weryfikacji, 3 przypadki możliwej publikacji powielonej, 2 pary wersja konferencyjna i czasopiśmiennicza, 1 fałszywy alarm. |
| 4 | 3, 8 | Zera w starszych rocznikach tłumaczono tylko opóźnieniem cytowań i hipotezą *sleeping beauties*. | Pominięto opóźnienie indeksowania. Rekordy z 2023 r. dodane do Scopusa później (heurystyka EID): 17,6% zer, pozostałe 2,0%. |
| 5 | 3, 6.2 | Pole `Year` traktowano jako datę publikacji. | 278 rekordów ma w DOI rok wcześniejszy niż `Year` (publikacja online-first). Najczęściej cytowana praca ma `Year` 2024 i DOI z 2023 r. |
| 6 | 6 | Globalny próg Tukeya i top 1% opisano jako koncentrację oddziaływania. | To w dużej mierze efekt wieku kohorty: wszystkie 89 rekordów top 1% pochodzi z lat 2023–2025, żaden z 2026 r. |
| 7 | 4 | Scenariusz „usuń dowolne puste pole” to słaby test; brak scenariusza realistycznego. | Dodano filtr pól rdzeniowych: usuwa 9,6% rekordów, nieproporcjonalnie publikacje konferencyjne i starsze. |
| 8 | Streszczenie | „Rekordy niekompletne i niecytowane” — każdy rekord jest niekompletny, więc określenie nic nie wnosi. | Przeformułowano. |
| 9 | 7.2, 7.5, 7.1 | 57,5% opisano jako liczbę z abstraktu (to wartość wyliczona); „retrieval-based” przetłumaczono jako „systemy wyszukiwawcze”; pominięto zakres próby PNAS. | Oznaczono wartość wyliczoną, dodano przedział ufności DOR, poprawiono tłumaczenie i zakres próby. |
| 10 | 13 (CSV) | Flaga `Pusty_adres_kor_semantycznie` obejmuje 1 609 rekordów (1 595 pustych + 14 z samymi separatorami), a raport mówi o 14. | W pliku v2 rozdzielono flagi `Adres_kor_pusty` i `Adres_kor_tylko_separatory`. |
| 11 | 12 | Kod wypisuje indeksy pandas liczone od 0, a raport numeruje rekordy od 1. Duplikaty tytułów bez normalizacji, „Top 89” wpisane na sztywno. | Poprawiony kod; pełny skrypt w pliku towarzyszącym. |
| 12 | 4, 9 | Drobne sformułowania: „usunięcie dowolnego niekompletnego rekordu”; nadinterpretacja „jedynego rekordu z 2022 r.” | Poprawiono. |

## Streszczenie wykonawcze

Zbiór obejmuje 8 841 rekordów i 33 kolumny. Zawiera 141 045 cytowań, 63 444 dosłownie puste pola i 3 432 publikacje bez cytowań. Żaden rekord nie jest kompletny we wszystkich 33 polach, dlatego usunięcie każdego rekordu z jakimkolwiek pustym polem zniszczyłoby cały zbiór. Realistyczny filtr ograniczony do pól rdzeniowych usuwa 848 rekordów (9,6%), ale robi to nierówno: publikacji konferencyjnych traci 15,9%, artykułów 7,0%. Usunięcie publikacji bez cytowań podniosłoby średnią z 15,95 do 26,08 (+63,45%), a medianę z 1 do 6, choć liczba cytowań się nie zmienia.

Zbiór zawiera co najmniej 5 technicznych duplikatów (jedna publikacja pod dwoma EID) i jeden prawdopodobny. Liczba unikatowych prac wynosi więc około 8 835, nie 8 841. Braki indeksowanych słów kluczowych są cechą źródła, a nie typu dokumentu. Rozkład cytowań jest zdominowany przez wiek rekordu: rekordy z lat 2023–2024 stanowią 18,6% zbioru i skupiają 67,9% cytowań. Rocznik `Year` nie zawsze odpowiada dacie pierwszej publikacji, a część starszych prac trafiła do Scopusa z opóźnieniem.

Należy rozróżniać anomalię techniczną, brak strukturalny, odstępstwo statystyczne i potencjalny sygnał rozwoju nauki. Zero cytowań nie jest brakiem danych, a wysoka cytowalność nie dowodzi poprawności metodologicznej. Wśród publikacji niecytowanych, które nie mają braków w polach rdzeniowych, są prace o integralności nauki, automatyzacji przeglądów systematycznych, ryzyku halucynacji w medycynie, dostępności AI i nierównościach w produkcji wiedzy.

**Decyzja nadrzędna:** zachować wszystkie rekordy w warstwie źródłowej. Nadawać flagi jakości i podejmować decyzje zależnie od celu analizy. Nie stosować automatycznego `dropna()` ani eliminacji obserwacji odstających. Przed analizą cytowań scalić techniczne duplikaty w warstwie ENRICHED, a cytowalność porównywać wyłącznie w kohortach rok × typ dokumentu.

## 1. Charakterystyka zbioru

| Wskaźnik | Wartość |
| --- | --- |
| Rekordy | 8 841 |
| Kolumny | 33 |
| Komórki | 291 753 |
| Puste komórki | 63 444 |
| Udział pustych komórek | 21,75% |
| Cytowania łącznie | 141 045 |
| Okres | 2022–2026 (rok 2022: jeden rekord) |
| Zero cytowań | 3 432 (38,82%) |
| Unikatowe EID | 8 841 |
| Szacowana liczba unikatowych prac | ok. 8 835 (po scaleniu 5 technicznych duplikatów i 1 prawdopodobnego, sekcja 10) |

### Typy dokumentów i status publikacji

| Typ dokumentu | Liczba | Udział |
| --- | --- | --- |
| Article | 5 576 | 63,07% |
| Conference paper | 2 698 | 30,52% |
| Review | 567 | 6,41% |

| Status | Liczba | Udział |
| --- | --- | --- |
| Final | 8 331 | 94,23% |
| Article in press | 510 | 5,77% |

Tematyka eksportu koncentruje się na generatywnej AI, LLM, szkolnictwie wyższym, integralności akademickiej, publikowaniu naukowym i zastosowaniach AI. Nie znamy pierwotnego zapytania Scopus, jego kryteriów włączenia ani kompletności eksportu. Wzrost liczby rekordów nie może być automatycznie interpretowany jako tempo wzrostu całej światowej nauki.

## 2. Analiza brakujących wartości

Wczytano wszystkie kolumny jako tekst, z `keep_default_na=False`. Pozwala to odróżniać puste ciągi, literalne znaczniki braku i liczbową wartość zero. CSV nie pozwala ustalić, czy źródłowa baza danych używała rzeczywistego SQL NULL, czy pustego ciągu; w raporcie mowa o reprezentacji w eksporcie.

### 2.1. Pełny profil 33 pól

| Pole | Puste pola | Udział |
| --- | --- | --- |
| PubMed ID | 8 302 | 93,90% |
| CODEN | 8 254 | 93,36% |
| Editors | 7 564 | 85,56% |
| ISBN | 6 460 | 73,07% |
| Art. No. | 5 942 | 67,21% |
| Index Keywords | 4 636 | 52,44% |
| Issue | 4 395 | 49,71% |
| Page end | 4 161 | 47,06% |
| Page start | 4 152 | 46,96% |
| Open Access | 3 196 | 36,15% |
| Volume | 2 386 | 26,99% |
| Correspondence Address | 1 595 | 18,04% |
| ISSN | 1 451 | 16,41% |
| Author Keywords | 524 | 5,93% |
| DOI | 359 | 4,06% |
| Affiliations | 22 | 0,25% |
| Authors with affiliations | 21 | 0,24% |
| Publisher | 16 | 0,18% |
| Author(s) ID | 3 | 0,03% |
| Authors | 2 | 0,02% |
| Author full names | 2 | 0,02% |
| Abbreviated Source Title | 1 | 0,01% |
| Title | 0 | 0,00% |
| Year | 0 | 0,00% |
| Source title | 0 | 0,00% |
| Abstract | 0 | 0,00% |
| Link | 0 | 0,00% |
| Cited by | 0 | 0,00% |
| Language of Original Document | 0 | 0,00% |
| Document Type | 0 | 0,00% |
| Publication Stage | 0 | 0,00% |
| Source | 0 | 0,00% |
| EID | 0 | 0,00% |

### 2.2. Znaczniki specjalne i niespójności

| Zjawisko | Liczba |
| --- | --- |
| Dosłowne `[No abstract available]` | 33 |
| Dosłowne `undefined` (język) | 1 |
| Niepuste adresy korespondencyjne zawierające tylko średniki i białe znaki | 14 |
| Dosłowne `null`, `NaN`, `None`, `N/A` (całe pole, bez uwzględniania wielkości liter) | 0 |
| Pola zawierające wyłącznie białe znaki (niepuste) | 0 |
| Brakujące / nienumeryczne cytowania | 0 |
| Ujemne cytowania | 0 |
| Powtórzone EID | 0 |
| Brak obu numerów stron, ale obecny numer artykułu | 2822 |
| Brak obu numerów stron i numeru artykułu | 1330 |
| Tylko jeden z dwóch numerów stron | 9 |

Pustych adresów korespondencyjnych jest łącznie 1 609 (1 595 dosłownie pustych i 14 zawierających wyłącznie separatory). W pliku audytu v1 flaga `Pusty_adres_kor_semantycznie` obejmowała obie grupy, mimo że jej nazwa sugeruje tylko drugą. W pliku v2 rozdzielono je na dwie flagi.

### 2.3. Braki strukturalne a techniczne

- **PubMed ID (93,90% pustych):** naturalny brak w wielu dyscyplinach poza zakresem PubMed. Nie jest sam w sobie dowodem błędu ani nieobecności w PubMed.
- **CODEN, ISBN, ISSN, Editors:** stosowalność zależy od typu i źródła dokumentu; brak może być normalny. Nie imputować fikcyjnych identyfikatorów.
- **Page start, Page end, Art. No.:** 2 822 publikacje bez obu numerów stron mają numer artykułu. To alternatywny mechanizm identyfikacji, nie usterka. W 1 330 przypadkach nie ma żadnego z tych trzech pól; sprawdzić status publikacji, źródło i format.
- **Open Access:** puste pole oznacza nieznany lub niewykazany status w eksporcie, nie automatycznie zamknięty dostęp.
- **DOI:** brak nie oznacza nieistnienia pracy; identyfikować przez EID, tytuł, autorów i źródło.
- **Abstract:** znacznik braku abstraktu nie jest treścią abstraktu. Nie tworzyć streszczenia na podstawie samego tytułu jako rzekomego tekstu źródłowego.
- **Affiliations i Author(s) ID:** braki ograniczają mapowanie instytucji i autorów, ale nie unieważniają publikacji.
- **Author Keywords:** pochodzą od autorów; ich brak zależy od praktyk autorów i wymogów czasopisma.
- **Index Keywords:** brak jest cechą źródła, a nie pojedynczego rekordu (sekcja 4.1). W źródłach z co najmniej pięcioma rekordami 2 942 z 3 022 braków (97,4%) przypada na czasopisma, w których indeksowanych słów kluczowych nie ma żaden rekord. Najbardziej prawdopodobne wyjaśnienie: słowa te nadawane są z kontrolowanych słowników tylko dla źródeł objętych określonymi bazami indeksującymi. To brak strukturalny, a nie losowy ani MNAR.

## 3. Zera nie są brakami danych

Wartość `Cited by = 0` oznacza zerową liczbę cytowań zarejestrowanych w tym eksporcie. Nie jest równoznaczna z zerowym wpływem, brakiem wartości naukowej ani zerową liczbą cytowań we wszystkich bazach. Nie zastępować zer średnią, medianą ani `NaN`.

| Rok | Publikacje | Zero cytowań | Udział zer | Suma cytowań | Średnia | Mediana |
| --- | --- | --- | --- | --- | --- | --- |
| 2022 | 1 | 0 | 0,00% | 103 | 103,00 | 103,00 |
| 2023 | 359 | 10 | 2,79% | 39 432 | 109,84 | 28,00 |
| 2024 | 1 285 | 93 | 7,24% | 56 301 | 43,81 | 13,00 |
| 2025 | 2 799 | 604 | 21,58% | 36 734 | 13,12 | 4,00 |
| 2026 | 4 397 | 2 725 | 61,97% | 8 475 | 1,93 | 0,00 |

W 2026 roku 2 725 spośród 4 397 rekordów nie mają cytowań (61,97%). Rozkład jest zgodny z mechanizmem *citation lag*, czyli opóźnieniem cytowania względem publikacji. Jest to interpretacja obserwowanej zależności, nie dowód mechanizmu przyczynowego. Na liczbę cytowań wpływają także dyscyplina, typ dokumentu, widoczność, status indeksowania i inne czynniki.

Wersja 1 pominęła trzy dodatkowe czynniki czasowe, które działają niezależnie od opóźnienia cytowań:

1. **Opóźnienie indeksowania.** Rekord mógł trafić do Scopusa długo po publikacji, więc krócej zbierał cytowania. Eksport nie podaje daty indeksowania, ale numeracja EID rośnie w czasie: serię 105… ma 99,4% rekordów z 2026 r. (4 371 z 4 397). Przyjęto więc heurystykę, że rekord z lat 2023–2024 z EID serii 86… lub 105… został dodany później.

   | Rocznik | Dodane później: N | Udział zer | Pozostałe: N | Udział zer |
   | --- | --- | --- | --- | --- |
   | 2023 | 17 | 17,6% | 342 | 2,0% |
   | 2024 | 161 | 21,7% | 1 124 | 5,2% |

2. **Publikacja online-first.** `Year` to rok wydania zeszytu, nie pierwszej publikacji. 278 rekordów ma w DOI rok wcześniejszy niż `Year`; to dolna granica, bo większość DOI nie zawiera roku. Najczęściej cytowana praca w eksporcie (*Chatting and cheating*) ma `Year` 2024, ale DOI z 2023 r.
3. **Status publikacji.** Wśród rekordów *Article in press* 60,2% nie ma cytowań, wśród *Final* 37,5%.

Porównanie roczników bez normalizacji faworyzuje starsze publikacje. Normalizacja po samym `Year` usuwa tylko część tego efektu. Usuwanie zer wyklucza najnowsze kierunki, w tym obszary, które mogą nie mieć jeszcze ugruntowanych sieci cytowań.

## 4. Eksperyment: konsekwencje czyszczenia danych

Każdy filtr zastosowano niezależnie do pełnego zbioru. Wyników nie należy dodawać, ponieważ grupy rekordów mogą się pokrywać.

| Metoda | Pozostałe | Utracone rekordy | Utracone cytowania | Średnia pozostałych |
| --- | --- | --- | --- | --- |
| Zbiór oryginalny | 8 841 | 0 | 0 | 15,95 |
| Usuń zero cytowań | 5 409 | 3 432 | 0 | 26,08 |
| Usuń brak DOI | 8 482 | 359 | 1 185 | 16,49 |
| Usuń brak abstraktu | 8 808 | 33 | 644 | 15,94 |
| Usuń brak Author Keywords | 8 317 | 524 | 7 464 | 16,06 |
| Usuń brak Index Keywords | 4 205 | 4 636 | 89 879 | 12,17 |
| Usuń brak obu rodzajów słów kluczowych | 8 649 | 192 | 3 042 | 15,96 |
| Usuń dowolne puste pole | 0 | 8 841 | 141 045 | Nieokreślona |
| Usuń brak w polach rdzeniowych* | 7 993 | 848 | 8 534 | 16,58 |

\* Pola rdzeniowe: Authors, Title, Year, Source title, DOI, Author Keywords, Affiliations oraz abstrakt (pusty lub ze znacznikiem braku).

Usunięcie zer powoduje sztuczny wzrost średniej o 63,45%, a mediany z 1 do 6. Usunięcie rekordów bez indeksowanych słów kluczowych usuwa 89 879 cytowań. Usunięcie wszystkich rekordów z jakimkolwiek pustym polem pozostawia zbiór pusty: w każdym rekordzie co najmniej dwa pola są puste, mediana liczby pustych pól wynosi siedem, maksimum 16.

Scenariusz „dowolne puste pole” pokazuje skrajność, ale w praktyce nikt nie filtruje po polach PubMed ID czy CODEN. Bardziej pouczający jest filtr pól rdzeniowych, bo właśnie taki stosuje się w przygotowaniu danych do analizy. Średnia zmienia się nieznacznie, ale skład zbioru przesuwa się systematycznie:

| Grupa | Udział usuniętych rekordów |
| --- | --- |
| Conference paper | 15,9% |
| Article | 7,0% |
| Review | 5,3% |
| Rok 2023 | 13,9% |
| Rok 2024 | 15,1% |
| Rok 2025 | 11,1% |
| Rok 2026 | 6,7% |
| Rok 2022 | 100% (1 rekord) |

Filtr, który na pierwszy rzut oka „prawie nic nie zmienia”, nieproporcjonalnie wycina publikacje konferencyjne i starsze roczniki. Taki ukryty bias selekcyjny trudniej wykryć niż oczywisty efekt usuwania zer.

### 4.1. Zależność braków od rodzaju dokumentu i od źródła

| Typ | N | Brak DOI | Brak Author Keywords | Brak Index Keywords | Brak obu Keywords |
| --- | --- | --- | --- | --- | --- |
| Article | 5 576 | 1,65% | 5,15% | 73,78% | 2,83% |
| Conference paper | 2 698 | 9,86% | 7,75% | 7,19% | 0,93% |
| Review | 567 | 0,18% | 4,94% | 57,85% | 1,59% |

Brak DOI występuje częściej w publikacjach konferencyjnych. Brak indeksowanych słów kluczowych też różni się między typami dokumentów, ale **typ dokumentu nie jest przyczyną, tylko zmienną zakłócającą**. Wersja 1 wyciągnęła wniosek z tabeli powyżej bez sprawdzenia źródła publikacji. Rozkład według źródła pokazuje, co faktycznie decyduje:

| Sprawdzenie | Wynik |
| --- | --- |
| Trafność reguły „brak IK, jeśli w danym źródle brakuje go w większości rekordów” | 99,11% |
| Trafność reguły „brak IK, jeśli brakuje go w większości rekordów danego typu” | 78,57% |
| Źródła z co najmniej 30 rekordami, w których brak IK wynosi dokładnie 0% albo 100% | 30 z 36 |
| Braki IK w źródłach z co najmniej 5 rekordami, przypadające na źródła całkowicie bez IK | 2 942 z 3 022 |

Przykłady źródeł zawsze bez IK: *Education Sciences* (194 rekordy), *Frontiers in Education* (193), *Frontiers in Psychology* (113), *Education and Information Technologies* (101). Zawsze z IK: *Lecture Notes in Networks and Systems* (132), *Communications in Computer and Information Science* (121), *Lecture Notes in Computer Science* (119). Publikacje konferencyjne mają mało braków IK, bo ukazują się głównie w seriach objętych indeksowaniem, a nie dlatego, że są konferencyjne. Reguła źródłowa obejmuje też źródła jednorekordowe, gdzie trafność jest trywialna; dlatego dodano kontrolę na źródłach z co najmniej 5 i 30 rekordami.

Wnioski:

- Mechanizm braków IK jest strukturalny i jawny: zależy od zasięgu indeksowania źródła. To nie MCAR ani MNAR, tylko brak warunkowany obserwowaną zmienną (MAR względem źródła), w praktyce deterministyczny.
- Filtr „usuń brak IK” usuwa całe czasopisma, głównie edukacyjne, które są rdzeniem badanego obszaru. Stąd utrata 89 879 cytowań.
- Zmiennej `Index Keywords` nie należy używać do porównań między źródłami, np. w mapach terminów, bez warstwy terminów wyprowadzonych z tytułu i abstraktu.

Sam rozkład braków nie pozwala ogólnie rozróżnić MAR i MNAR dla innych pól. Nie należy zakładać mechanizmu MNAR wyłącznie na podstawie wysokiego odsetka braków.

## 5. Najważniejszy przypadek: tożsamość publikacji i rozbieżność cytowań

**Quantifying large language model usage in scientific papers**, Nature Human Behaviour, 2025.

| Pole | Rekord A | Rekord B |
| --- | --- | --- |
| Nr rekordu | 4374 | 4487 |
| EID | 2-s2.0-105012397263 | 2-s2.0-105025664623 |
| Year | 2025 | 2025 |
| Source title | Nature Human Behaviour | Nature Human Behaviour |
| Volume / Issue | 9 / 12 | 9 / 12 |
| Strony | 2599–2609 | 2599–2609 |
| Authors | Liang W. (tylko pierwszy autor) | Liang W.; Zhang Y.; Wu Z.; … Manning C.D.; Zou J. (14 autorów) |
| Publisher / ISSN | (puste) / (puste) | Nature Research / 23973374 |
| Cited by | 94 | 0 |
| DOI | (puste) | 10.1038/s41562-025-02273-8 |
| Author(s) ID | (puste) | 59638464900; 58954058200; 57209060863; 57189950866; 57310089600; 57552407600; 57209896240; 60013700600; 59820874700; 57191036750; 56145767700; 57206534134; 35280197500; 26326649300 |
| Affiliations | (puste) | Department of Computer Science, Stanford University, Stanford, CA, United States; Department of Electrical Engineering, Stanford University, Stanford, CA, United States; Graduate School of Education, Stanford University, Stanford, CA, United States; Department of Statistics, Stanford University, Stanford, CA, United States; Department of Computer Science, University of California, Santa Barbara, Santa Barbara, CA, United States; Goizueta Business School, Emory University, Atlanta, GA, United States; Department of Biomedical Data Science, Stanford University, Stanford, CA, United States; Department of Linguistics, Stanford University, Stanford, CA, United States |
| Language of Original Document | undefined | English |
| Publication Stage | Final | Final |

Abstrakt rekordu A: `[No abstract available]`. Rekord B posiada abstrakt i DOI [10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8).

Według abstraktu badanie obejmuje 1 121 912 preprintów i publikacji z okresu styczeń 2020 – wrzesień 2024. Na podstawie zmian częstości słów autorzy oszacowali udział treści modyfikowanych przez LLM: do 22% dla informatyki oraz do 9% dla matematyki i portfolio Nature. Nie jest to bezpośrednio zmierzony odsetek publikacji napisanych przez AI.

**Anomalia:** jeden rekord ma 94 cytowania i szczątkowe metadane, drugi zero cytowań i pełny opis. Eliminacja braków usunęłaby rekord A, eliminacja zer rekord B, więc razem usunęłyby publikację całkowicie.

**Korekta względem wersji 1:** wersja 1 uznała tożsamość rekordów za nierozstrzygalną bez weryfikacji. Eksport zawiera jednak pola, które ją rozstrzygają: ten sam tom, zeszyt i zakres stron. Erraty i sprostowania mają własne strony. Rekord A ma przy tym cechy niepełnego rekordu technicznego: tylko pierwszego autora, brak wydawcy, ISSN, DOI i afiliacji oraz język `undefined`. Klasyfikacja: **techniczny duplikat jednej publikacji**. Cytowania zostały przypisane do niepełnego rekordu, a pełny rekord ich nie ma.

**Rekomendacja:** zachować oba rekordy w warstwie RAW. W warstwie ENRICHED utworzyć rekord kanoniczny z metadanych rekordu B (4487) i liczby cytowań 94 z rekordu A. Potwierdzenie w Scopusie jest wskazane, ale nie jest warunkiem klasyfikacji. Cytowań nie sumować: tu suma i maksimum dają akurat to samo (94), ale w innych grupach będą się różnić (sekcja 10).

## 6. Anomalie statystyczne i koncentracja cytowań

| Miara | Wartość |
| --- | --- |
| Średnia | 15,95 |
| Mediana | 1,00 |
| Odchylenie standardowe (próby) | 73,28 |
| Minimum | 0,00 |
| Q1 | 0,00 |
| Q3 | 8,00 |
| IQR | 8,00 |
| 95. percentyl | 69,00 |
| 99. percentyl | 238,60 |
| Maksimum | 2576,00 |

Rozkład jest silnie prawostronnie asymetryczny i ma nadmiar zer (38,82%). Górna granica Tukeya Q3 + 1,5 × IQR wynosi 20 cytowań. Powyżej tej granicy znajduje się 1 243 publikacji. Najwyżej cytowane 89 rekordów, czyli rekordy na poziomie 99. percentyla lub wyżej (≥ 239 cytowań, około 1% zbioru), skupia 46 927 cytowań (33,27% sumy). Nie są to automatycznie błędne rekordy; ich usunięcie zniekształciłoby mapę oddziaływania naukowego.

**Korekta względem wersji 1:** globalne progi łączą kohorty w różnym wieku, więc mierzą głównie wiek publikacji, a nie nadzwyczajne oddziaływanie. Rekordy z lat 2023–2024 stanowią 18,6% zbioru i skupiają 67,9% cytowań. Wszystkie 89 rekordów top 1% pochodzi z lat 2023–2025 (43 z 2023 r., 40 z 2024 r., 6 z 2025 r.), żaden z 2026 r. Progi Tukeya liczone osobno dla roczników wyglądają zupełnie inaczej:

| Rocznik | Próg Tukeya | Rekordy powyżej progu |
| --- | --- | --- |
| 2023 | 236,5 | 43 |
| 2024 | 96,5 | 147 |
| 2025 | 31,0 | 298 |
| 2026 | 2,5 | 733 |

Reguła Tukeya zakłada w przybliżeniu symetryczny rozkład ciągły. Przy danych zliczeniowych z nadmiarem zer i ciężkim ogonem oznacza jako „odstające” kilkanaście procent obserwacji. Do wykrywania rekordów nietypowych lepiej używać percentyla w kohorcie rok × typ dokumentu (kolumna `Percentyl_w_kohorcie_rok_typ` w pliku v2) albo skali log(1 + cytowania). Flaga `Top_1proc_w_kohorcie_rok_typ` obejmuje 101 rekordów; w małych grupach (np. 2022 r., n = 1) ma charakter wyłącznie opisowy.

### 6.1. Pięć najwyżej cytowanych publikacji

| Tytuł i identyfikator | Rok | Cytowania | Znaczenie |
| --- | --- | --- | --- |
| Chatting and cheating: Ensuring academic integrity in the era of ChatGPT — [DOI: 10.1080/14703297.2023.2190148](https://doi.org/10.1080/14703297.2023.2190148) | 2024 | 2 576 | Integralność akademicka i ocenianie. |
| Students’ voices on generative AI: perceptions, benefits, and challenges in higher education — [DOI: 10.1186/s41239-023-00411-8](https://doi.org/10.1186/s41239-023-00411-8) | 2023 | 2 514 | Perspektywa 399 studentów i projektowanie polityki GenAI. |
| ChatGPT: A comprehensive review on background, applications, key challenges, bias, ethics, limitations and future scope — [DOI: 10.1016/j.iotcps.2023.04.003](https://doi.org/10.1016/j.iotcps.2023.04.003) | 2023 | 2 362 | Technologia, zastosowania, ograniczenia i etyka AI. |
| ChatGPT: Bullshit spewer or the end of traditional assessments in higher education? — [DOI: 10.37074/jalt.2023.6.1.9](https://doi.org/10.37074/jalt.2023.6.1.9) | 2023 | 1 728 | Konsekwencje generatywnej AI dla tradycyjnego oceniania. |
| A comprehensive AI policy education framework for university teaching and learning — [DOI: 10.1186/s41239-023-00408-3](https://doi.org/10.1186/s41239-023-00408-3) | 2023 | 1 561 | Ramy polityki AI; 457 studentów i 180 pracowników w badaniu. |

Wysokie oddziaływanie cytowaniowe nie dowodzi jakości metodologicznej, pozytywnego wpływu ani prawdziwości tez. Cytowania mogą mieć także charakter krytyczny. Pierwsza pozycja ma w eksporcie `Year` 2024, ale DOI z 2023 r. (publikacja online-first). W kohorcie 2024 jest więc rekordem o dłuższym oknie cytowań niż pozostałe.

### 6.2. Normalizacja względem roku i typu dokumentu

Poniżej progi 99. percentyla obliczone wewnątrz grup. W bardzo małych grupach wartości mają ograniczoną wartość interpretacyjną; nie należy traktować ich jako stabilnych norm dyscyplinarnych. Grupowanie po `Year` nie wyrównuje okna cytowań w pełni: prace online-first i prace zaindeksowane z opóźnieniem (sekcja 3) trafiają do kohort o innym rzeczywistym czasie ekspozycji.

| Rok | Typ | N | 99. percentyl |
| --- | --- | --- | --- |
| 2022 | Conference paper | 1 | 103,00 |
| 2023 | Article | 203 | 1547,78 |
| 2023 | Conference paper | 133 | 250,04 |
| 2023 | Review | 23 | 1965,34 |
| 2024 | Article | 723 | 538,78 |
| 2024 | Conference paper | 485 | 72,48 |
| 2024 | Review | 77 | 570,68 |
| 2025 | Article | 1649 | 143,56 |
| 2025 | Conference paper | 1007 | 26,00 |
| 2025 | Review | 143 | 193,26 |
| 2026 | Article | 3001 | 30,00 |
| 2026 | Conference paper | 1072 | 3,00 |
| 2026 | Review | 324 | 23,77 |

## 7. Publikacje bez cytowań o potencjalnie istotnym znaczeniu naukowym

Poniższe osiem prac ma zero cytowań w badanym eksporcie. Wszystkie pochodzą z 2026 r. i są *Final*. Żadna z nich nie ma braków w polach rdzeniowych (sekcja 4). Ich puste pola to strony lub numery zeszytu i artykułu, Editors, ISBN, CODEN i PubMed ID. W trzech przypadkach brakuje Index Keywords; w dwóch z nich (15 i 41 rekordów w źródle) nie ma ich żaden rekord ze źródła, trzecie źródło ma tylko jeden rekord. W jednym przypadku brakuje też wydawcy i adresu korespondencyjnego. Zniknęłyby więc tylko przy filtrze zer lub przy usuwaniu wszystkich rekordów z jakimkolwiek pustym polem. Wybrane zostały celowo na podstawie treści i związku z procesami naukowymi, nie na podstawie zweryfikowanego przyszłego wpływu. Liczby pochodzą z abstraktów; wartości wyliczone z danych abstraktu oznaczono jako „wyliczone”. Nie przeprowadzono niezależnej replikacji ani oceny pełnego tekstu.

### 7.1. Integralność nauki

**Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers**

2026 | Proceedings of the National Academy of Sciences of the United States of America | 0 cytowań | rekord 485 | 2-s2.0-105055152167 | [DOI: 10.1073/pnas.2623869123](https://doi.org/10.1073/pnas.2623869123)

**Wyniki deklarowane w abstrakcie:** Warstwowa próba losowa 500 000 artykułów z pięciu dziedzin (chemia, fizyka, materiałoznawstwo, inżynieria, informatyka) z lat 2023–I kw. 2026, na podstawie OpenAlex. 1 135 referencji w 619 pracach sklasyfikowanych jako sfabrykowane; precyzja 85,8% w zamaskowanej ocenie eksperckiej. „Sfabrykowana” to etykieta operacyjna: tytułu nie odnaleziono w siedmiu źródłach. Częstość prac z takimi referencjami: 6,3 na 10 tys. w 2023 r. oraz 23,0 w I kwartale 2026 r.

**Potencjalne znaczenie:** Kontrola bibliografii, weryfikacja źródeł, recenzowanie. Klasyfikacja ma ograniczoną precyzję; nie utożsamiać wszystkich wskazań z potwierdzonymi przypadkami.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.2. Medycyna i bezpieczeństwo

**Hallucinated Evidence and Real-World Risk-Physicians' Intent to Act on AI-Generated Abstracts in Emergency Medicine and Trauma Surgery: Cross-Sectional, Vignette-Based Diagnostic Accuracy Study**

2026 | Journal of medical Internet research | 0 cytowań | rekord 499 | 2-s2.0-105056834963 | [DOI: 10.2196/91095](https://doi.org/10.2196/91095)

**Wyniki deklarowane w abstrakcie:** 20 lekarzy, 80 ocen abstraktów (po 40 prawdziwych i fałszywych); zamiar działania w 54/80 ocen. Swoistość 43% (17/40), czyli w 23/40 ocen fałszywych abstraktów deklarowano zamiar działania (57,5%; wartość wyliczona ze swoistości, nie podana wprost). Diagnostyczny iloraz szans 2,55 (95% CI 0,96–6,73).

**Potencjalne znaczenie:** Bezpieczeństwo pacjentów i ocena dowodów. Przedział ufności DOR obejmuje 1, czyli decyzje lekarzy nie odróżniały istotnie abstraktów prawdziwych od fałszywych. Mała próba; deklarowana intencja nie jest rzeczywistą procedurą kliniczną.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.3. Metodologia statystyczna

**A reproducible statistical evaluation framework for large-sample assessment of AI-generated medical references: cross-platform application of the reference hallucination score**

2026 | BMC Medical Research Methodology | 0 cytowań | rekord 3 | 2-s2.0-105048545279 | [DOI: 10.1186/s12874-026-02906-0](https://doi.org/10.1186/s12874-026-02906-0)

**Wyniki deklarowane w abstrakcie:** 3 150 referencji; różnice między modelami istotne statystycznie (p < 0,001), mała wielkość efektu η² = 0,007.

**Potencjalne znaczenie:** Rozróżnienie istotności statystycznej od praktycznej; reprodukowalne testowanie halucynacji.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.4. Dostępność i inkluzywność

**Who is more likely to use generative AI? Differences among students with and without disabilities across U.S. colleges and universities**

2026 | Computers in Human Behavior Reports | 0 cytowań | rekord 204 | 2-s2.0-105054836226 | [DOI: 10.1016/j.chbr.2026.101422](https://doi.org/10.1016/j.chbr.2026.101422)

**Wyniki deklarowane w abstrakcie:** 104 729 studentów; według abstraktu studenci z niepełnosprawnościami częściej korzystają z GenAI w pięciu analizowanych obszarach.

**Potencjalne znaczenie:** Projektowanie dostępnych systemów i polityki uczelni; zależność nie przesądza o przyczynowości.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.5. Braki danych jako problem naukowy

**Ethical implications of high attrition in AI-based mental health interventions: a systematic review and meta-analysis**

2026 | BMC Medical Ethics | 0 cytowań | rekord 44 | 2-s2.0-105050394673 | [DOI: 10.1186/s12910-026-01510-7](https://doi.org/10.1186/s12910-026-01510-7)

**Wyniki deklarowane w abstrakcie:** Metaanaliza 39 badań; łączny odsetek rezygnacji 17,04% (95% CI 11,46–23,38%); 9,25% dla agentów konwersacyjnych opartych na GenAI oraz 23,12% dla agentów *retrieval-based*, czyli wybierających odpowiedzi z gotowego zbioru (w wersji 1 błędnie: „systemy wyszukiwawcze”). Brakuje jakościowych informacji o przyczynach rezygnacji.

**Potencjalne znaczenie:** Rezygnacja jest informacją o procesie badawczym. Nie imputować przyczyn; testować wrażliwość wniosków na mechanizm braków.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.6. Automatyzacja procesu badawczego

**A retrieval-augmented LLM framework for PRISMA-aligned systematic reviews: a case study on action quality assessment**

2026 | Neural Computing and Applications | 0 cytowań | rekord 214 | 2-s2.0-105055545123 | [DOI: 10.1007/s00521-026-12546-6](https://doi.org/10.1007/s00521-026-12546-6)

**Wyniki deklarowane w abstrakcie:** RAG i PRISMA 2020; wykrywalność artykułów 71,28%, recall ekstrakcji zbiorów danych 85,11%, 25 dodatkowych źródeł danych.

**Potencjalne znaczenie:** Reprodukowalność przeglądów i ocena kompletności wyszukiwania; nie zastępuje walidacji eksperckiej.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.7. Ekonomia i wiarygodność źródeł

**LLM Hallucination of Citations in Economics Persists With Web-Enabled Models**

2026 | Southern Economic Journal | 0 cytowań | rekord 614 | 2-s2.0-105052978673 | [DOI: 10.1002/soej.70069](https://doi.org/10.1002/soej.70069)

**Wyniki deklarowane w abstrakcie:** Autorzy wskazują, że halucynacje cytowań utrzymują się również w modelach z dostępem do sieci.

**Potencjalne znaczenie:** Weryfikacja źródeł w analizach ekonomicznych; dostęp do internetu nie gwarantuje prawidłowych cytowań.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.8. Agentowa AI w szkolnictwie wyższym

**A systematic review of the roles of agentic AI in higher education**

2026 | Social Sciences and Humanities Open | 0 cytowań | rekord 23 | 2-s2.0-105047737686 | [DOI: 10.1016/j.ssaho.2026.103418](https://doi.org/10.1016/j.ssaho.2026.103418)

**Wyniki deklarowane w abstrakcie:** Przegląd 48 badań nad agentową AI w szkolnictwie wyższym.

**Potencjalne znaczenie:** Potencjalne zmiany w organizacji uczenia, autonomii narzędzi i zarządzaniu procesami edukacyjnymi.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

## 8. Starsze prace o zerowej liczbie cytowań

Dziesięć publikacji z 2023 r. ma zero cytowań; dziewięć to publikacje konferencyjne. Poniżej pełny wykaz. Ich zerowa cytowalność nie dowodzi braku wartości, ale też nie dowodzi ukrytej przełomowości. Kandydatów do analizy zjawiska *sleeping beauties* można potwierdzić dopiero obserwując późniejszy wzrost cytowań.

**Korekta względem wersji 1:** trzy z dziesięciu rekordów (8552, 8605, 8763) mają EID z serii nadawanej później (86… lub 105…; heurystyka z sekcji 3). Prawdopodobnie trafiły do Scopusa z opóźnieniem, więc ich zero może wynikać z krótkiej obecności w bazie, a nie z braku zainteresowania. Te trzy rekordy nie powinny być kandydatami do analizy *sleeping beauties*, dopóki nie zostanie ustalona data ich indeksowania.

| Nr rekordu | Tytuł | Typ | Seria EID | Identyfikator |
| --- | --- | --- | --- | --- |
| 8504 | Prototyping a Virtual Tutor with Modular Teaching Styles | Conference paper | 85 | [DOI: 10.18420/delfi2023-56](https://doi.org/10.18420/delfi2023-56) |
| 8550 | TEACHING ENGINEERING COURSES IN THE DIGITAL TRANSFORMATION ERA | Conference paper | 85 | [DOI: 10.1115/IMECE2023-114307](https://doi.org/10.1115/IMECE2023-114307) |
| 8551 | Assessing the use of ChatGPT for learning new languages in the higher education sector | Conference paper | 85 | [Scopus: 2-s2.0-85192881615](https://www.scopus.com/pages/publications/85192881615?origin=resultslist) |
| 8552 | Collaborative approach in the programme design and development - A case study in a Postgraduate Certificate in Computer and Information Sciences | Conference paper | **105** | [DOI: 10.14742/apubs.2023.495](https://doi.org/10.14742/apubs.2023.495) |
| 8592 | Exploring Large Language Model Interfaces Through Critical and Participatory Design | Conference paper | 85 | [Scopus: 2-s2.0-85172909289](https://www.scopus.com/pages/publications/85172909289?origin=resultslist) |
| 8605 | Knowledge Acquisition from Student Lecture Reflection Data: Leveraging Large Language Models and Tacit Knowledge | Conference paper | **86** | [DOI: 10.1109/AIRoSIP58759.2023.10873911](https://doi.org/10.1109/AIRoSIP58759.2023.10873911) |
| 8687 | Disclosure of Support Statement: Increasing student transparency about support from software like ChatGPT | Conference paper | 85 | [DOI: 10.54808/IMSCI2023.01.51](https://doi.org/10.54808/IMSCI2023.01.51) |
| 8744 | Everything is Just Beginning: ChatGPT in the Educational and Scientific Space of Ukrainian Universities | Conference paper | 85 | [DOI: 10.1109/MEES61502.2023.10402441](https://doi.org/10.1109/MEES61502.2023.10402441) |
| 8763 | GENERATIVE AI: CHALLENGES TO ACADEMIC QUALITY; [ГЕНЕРАТИВТІ ЖИ: АКАДЕМИЯЛЫҚ САПА МӘСЕЛЕЛЕРІ]; [ГЕНЕРАТИВНЫЙ ИИ: ПРОБЛЕМЫ АКАДЕМИЧЕСКОГО КАЧЕСТВА] | Article | **105** | [DOI: 10.55452/1998-6688-2023-20-3-17-25](https://doi.org/10.55452/1998-6688-2023-20-3-17-25) |
| 8796 | ChatGPT and Generative AIs: What It Means for Academic Assessments | Conference paper | 85 | [Scopus: 2-s2.0-85173055060](https://www.scopus.com/pages/publications/85173055060?origin=resultslist) |

Szczególne przykłady: Disclosure of Support Statement (pilotaż ujawniania wsparcia AI w pracach akademickich), Everything is Just Beginning (badanie 135 nauczycieli i 428 studentów w Ukrainie), Exploring Large Language Model Interfaces Through Critical and Participatory Design (projektowanie partycypacyjne i grupy marginalizowane), Prototyping a Virtual Tutor (modularne style nauczania), Knowledge Acquisition from Student Lecture Reflection Data (wydobywanie wiedzy ukrytej za pomocą LLM).

## 9. Braki metadanych ukrywające obszary nauki

| Nr | Tytuł | Cytowania | Anomalia i znaczenie | Identyfikator |
| --- | --- | --- | --- | --- |
| 8685 | The CLEAR path: A framework for enhancing information literacy through prompt engineering | 393 | Brak obu rodzajów słów kluczowych; kompetencje informacyjne i prompt engineering. | [DOI: 10.1016/j.acalib.2023.102720](https://doi.org/10.1016/j.acalib.2023.102720) |
| 7145 | Generative Artificial Intelligence in Business: Towards a Strategic Human Resource Management Framework | 219 | Brak obu rodzajów słów kluczowych; strategiczne zarządzanie zasobami ludzkimi. | [DOI: 10.1111/1467-8551.12824](https://doi.org/10.1111/1467-8551.12824) |
| 7127 | AI and ethics: Investigating the first policy responses of higher education institutions to the challenge of generative AI | 208 | Brak obu rodzajów słów kluczowych; polityki uczelni. | [DOI: 10.1057/s41599-024-03526-z](https://doi.org/10.1057/s41599-024-03526-z) |
| 4668 | Exploring the factors affecting the adoption AI techniques in higher education: insights from teachers' perspectives on ChatGPT | 202 | Brak abstraktu; adopcja AI w edukacji. | [DOI: 10.1108/JRIT-09-2023-0129](https://doi.org/10.1108/JRIT-09-2023-0129) |
| 8833 | You Reap What You Sow: On the Challenges of Bias Evaluation Under Multilingual Settings | 103 | Brak DOI; jedyna publikacja z 2022 r.; wielojęzyczna ocena stronniczości. | [Scopus: 2-s2.0-85129518189](https://www.scopus.com/pages/publications/85129518189?origin=resultslist) |
| 3397 | Using AI to help generate disability scholarship | 9 | Brak afiliacji; dostępność i produkcja wiedzy. | [DOI: 10.1080/09687599.2025.2505870](https://doi.org/10.1080/09687599.2025.2505870) |

Usunięcie jedynej publikacji z 2022 r. z powodu braku DOI wyeliminowałoby ten rok z eksportu. Nie należy jednak traktować tego jednego rekordu jako reprezentacji „roku 2022 na mapie obszaru”: przy 359 rekordach z 2023 r. pojedynczy rekord z 2022 r. najpewniej leży na granicy zakresu zapytania, którego nie znamy. Usunięcie pracy CLEAR z powodu braku słów kluczowych wyklucza 393 cytowania i potencjalnie ważny węzeł kompetencji informacyjnych. Warto rozważyć ekstrakcję terminów z tytułu i abstraktu do osobnej, jawnie oznaczonej warstwy danych pochodnych.

## 10. Duplikaty i konflikty metadanych

Brak powtarzających się EID nie gwarantuje braku duplikatów bibliograficznych. Dokładne porównanie tytułów (z pominięciem wielkości liter) daje 11 grup i 22 rekordy, a dwie z tych par mają też identyczny niepusty DOI. Po normalizacji tytułów (Unicode NFKC, usunięcie interpunkcji i myślników, ujednolicenie spacji) grup jest 13, a rekordów 26.

**Korekta względem wersji 1:** wersja 1 przedstawiła wszystkie grupy jako jednakowe „konflikty wymagające weryfikacji”. Porównanie tomu, zeszytu, stron, autorów i źródła w samym eksporcie pozwala większość z nich sklasyfikować. To decyzje warstwy REVIEW: zapisano je w skrypcie (`DUP_REVIEW`) i w pliku `audyt_scopus_8841_v2.csv` (kolumny `Duplikat_grupa`, `Duplikat_status`, `Duplikat_rekord_kanoniczny`, `Rekord_nadmiarowy`).

| Grupa | Rekordy | Status | Dowód w eksporcie | Rekord kanoniczny | Cytowania (maks.–suma) |
| --- | --- | --- | --- | --- | --- |
| G01 | 4374, 4487 | Duplikat techniczny | *Quantifying LLM usage…*: tom 9(12), strony 2599–2609; 4374 z jednym autorem, bez DOI (sekcja 5) | 4487 | 94–94 |
| G02 | 1729, 5239 | Duplikat techniczny | *Academic Advising Chatbot…*: ten sam DOI, strony 195–202, autorzy i ISBN; konferencja ACMSE 2025, a rekord 1729 ma `Year` 2026 | 5239 | 13–16 |
| G03 | 2669, 6468 | Duplikat techniczny | Okulistyka: ten sam DOI i autorzy; prefiks DOI `tjo` wskazuje *Taiwan Journal of Ophthalmology*; 6468 to *Article in press* przypisany do *Saudi Journal of Ophthalmology* (ten sam wydawca) | 2669 | 1–1 |
| G04 | 8172, 8263 | Duplikat techniczny | *Decoding GenAI-assisted…*: PACIS 2024 pod dwoma wariantami nazwy źródła, ci sami autorzy, brak DOI | 8172 | 5–5 |
| G05 | 7509, 7706 | Duplikat techniczny | *ScholarGPT…*: PACIS 2024 pod dwoma wariantami nazwy źródła, ci sami autorzy, brak DOI | 7509 | 3–3 |
| G06 | 5091, 6377 | Duplikat prawdopodobny | *Technology and Labor Markets…*: Brookings Papers, te same strony 215–292, różne DOI; w 6377 zniekształcone nazwisko („Huben L.I.U.”) | 5091 | 0–0 |
| G07 | 1830, 4220 | Do pilnej weryfikacji | *The impact of AI-based feedback…*: *Acta Innovations*, ten sam tytuł w tomie 60 (s. 390–403, bez DOI) i 61 (s. 734–746); w 1830 hiszpańskie nazwiska przetłumaczone na angielski („Goat”, „Blacksmith”). Możliwa podwójna publikacja w jednym czasopiśmie lub błąd indeksowania | — | — |
| G08 | 6277, 8325 | Możliwa publikacja powielona | *Adaptive shift…*: ci sami autorzy, QIQC 2024 i SPIE 2025, różne DOI | — | — |
| G09 | 5850, 5996 | Możliwa publikacja powielona | *Integrating Open-Source LLMs…*: dwie różne konferencje IEEE 2025, częściowo ci sami autorzy | — | — |
| G10 | 8602, 8733 | Możliwa publikacja powielona | *Navigating the Terrain…*: ci sami autorzy, ICIS 2023 i ACIS 2023 | — | — |
| G11 | 5928, 7824 | Wersja konferencyjna i czasopiśmiennicza | *AI-Augmented Advising…*: PMLR 2024, potem *Journal of Learning Analytics* 2025 | — (dwie prace) | — |
| G12 | 719, 2003 | Wersja konferencyjna i czasopiśmiennicza | *Computable Knowledge Discovery…*: INTERMAG Short Papers 2026 i *IEEE Transactions on Magnetics*; wykryta dopiero po normalizacji (myślnik w „Model-Driven”) | — (dwie prace) | — |
| G13 | 3283, 3670 | Różne prace (fałszywy alarm) | *Discussion of „Addressing the Challenges…”*: dwa komentarze innych autorów, różne strony | — (dwie prace) | — |

Konsekwencje:

- **Liczba rekordów nadmiarowych:** 5 pewnych i 1 prawdopodobny. Liczba unikatowych prac to około 8 835. Wpływ na sumę cytowań jest marginalny (najwyżej kilka cytowań), ale w analizach na poziomie rekordu duplikat dzieli cytowania jednej pracy między dwa EID, jak w sekcji 5.
- **Cytowania rekordu kanonicznego** należy podawać jako przedział od maksimum do sumy, bo nie wiadomo, czy cytowania obu EID się pokrywają. W grupie G02 to 13–16.
- **Grupy G07–G10** dotyczą możliwego powielania publikacji przez autorów, a nie tylko jakości metadanych. Takich rekordów nie wolno scalać automatycznie. Mają znaczenie dla analizy integralności, która jest jednym z tematów tego eksportu.
- **Dopasowanie po samym tytule jest niewystarczające** w obie strony: pomija warianty zapisu (G12) i łączy różne prace o identycznym tytule (G13). Lepszy klucz to znormalizowany tytuł z nazwiskiem pierwszego autora, a jako dowód tożsamości tom, zeszyt i strony. Taki klucz wskazuje też pokrewne prace o różnych tytułach, np. 8747 i 8238 (*Applying ChatGPT to tackle the side effects of personal learning environments…*), 6342 i 3452 (*Exploring the affordances of generative AI in academic writing…*) oraz 8756 i 7894 (*Large language models for sustainable assessment and feedback…*). To nie duplikaty, lecz rodziny publikacji tych samych autorów.

## 11. Model decyzyjny czyszczenia danych naukowych

```mermaid
flowchart TD
  A[Rekord Scopus] --> B{Nietypowa wartość?}
  B -->|Nie| C[Zachowaj bez zmian]
  B -->|Tak| D[Ustal przyczynę: pole, typ, rok, źródło, treść]
  D --> E[Brak strukturalny]
  D --> F[Konflikt techniczny]
  D --> G[Anomalia merytoryczna lub statystyczna]
  E --> H[Zachowaj i oznacz]
  F --> I[Weryfikuj i udokumentuj]
  G --> J[Zachowaj i analizuj]
  C --> K[Historia decyzji]
  H --> K
  I --> K
  J --> K
```

Diagram jest schematem metodologicznym, nie rzeczywistą siecią cytowań.

| Sytuacja | Działanie |
| --- | --- |
| Zero cytowań | Zachować |
| Brak DOI | Zachować; identyfikować przez EID |
| Brak abstraktu | Zachować; ewentualnie uzupełnić ze zweryfikowanego źródła |
| Brak słów kluczowych | Zachować; ekstrakcja do odrębnych pól |
| Brak PubMed ID | Ocenić stosowalność pola |
| Ekstremalnie wysoka cytowalność | Zachować; raportować wrażliwość statystyk |
| Powtarzający się DOI lub tytuł | Porównać tom, zeszyt, strony i autorów. Duplikat techniczny scalić w warstwie ENRICHED (cytowania jako przedział maks.–suma). Możliwą publikację powieloną oznaczyć, nie scalać |
| Braki pola zależne od źródła (np. Index Keywords) | Traktować jako cechę źródła; nie porównywać między źródłami bez warstwy terminów pochodnych |
| Porównanie cytowalności | Tylko w kohortach rok × typ; oznaczać online-first i późne indeksowanie |
| Puste Open Access | Nieznany status, nie „zamknięty” |
| Nieznana afiliacja | Oznaczyć jako nieznaną; nie imputować instytucji |
| Niszowa dyscyplina | Oceniać w kontekście dyscypliny |
| Nietypowy wynik badania | Pogłębiona ocena metodologiczna i merytoryczna |

### 11.1. Zalecana architektura danych

1. Warstwa RAW: nienaruszony eksport źródłowy, identyfikatory i data eksportu.
2. Warstwa QUALITY: flagi braków, zer, konfliktów, obserwacji odstających i stosowalności pól.
3. Warstwa ENRICHED: zweryfikowane uzupełnienia metadanych oraz osobne cechy wyprowadzone z tekstu, ze źródłem i datą.
4. Warstwa ANALYTICS: odrębne widoki dostosowane do konkretnego pytania, np. cytowania, instytucje, sieć terminów. Każdy filtr z raportem utraty danych.
5. Warstwa REVIEW: kandydaci do eksperckiej lektury oraz decyzje o łączeniu rekordów. Nie zastępować oceny naukowej wynikiem automatycznego scoringu.

## 12. Reprodukowalny eksperyment w Pythonie

Poniższy kod odtwarza podstawowe liczby, tabelę braków, scenariusze filtrowania (w tym filtr rdzeniowy), test źródło a typ dokumentu oraz kandydatów na duplikaty. Pełny skrypt `audyt_scopus_v2.py` odtwarza wszystkie liczby tej wersji i zapisuje plik `audyt_scopus_8841_v2.csv`: `python audyt_scopus_v2.py eksport.zip katalog_wyjsciowy`. Wymaga Pythona 3.9+ i pandas.

Zmiany względem kodu z wersji 1: numery rekordów liczone od 1, zgodnie z tabelami raportu (wersja 1 wypisywała indeksy pandas od 0, np. 1728 zamiast 1729); normalizacja tytułów przy szukaniu duplikatów; liczba rekordów top 1% wyznaczana z percentyla zamiast wpisanej na sztywno; dodane testy z sekcji 3, 4 i 4.1.

```python
import re
import unicodedata
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

archive = Path("export_a93d3fae-2d76-4b6e-b823-4d3815f08d35_2026-12-09T113900.987400583.zip")
with ZipFile(archive) as z:
    csv_name = next(n for n in z.namelist() if n.endswith('.csv'))
    with z.open(csv_name) as f:
        df = pd.read_csv(f, dtype=str, keep_default_na=False)

df.index = pd.RangeIndex(1, len(df) + 1, name='Nr')  # numeracja jak w raporcie
blank = df.eq('')
cited = pd.to_numeric(df['Cited by'], errors='coerce')
year = df['Year'].astype(int)
assert cited.notna().all() and (cited >= 0).all() and df['EID'].is_unique

print('Wymiary:', df.shape, '| suma cytowań:', cited.sum(),
      '| puste pola:', blank.sum().sum(), '| zera:', cited.eq(0).sum())
print(pd.DataFrame({'n': blank.sum(), 'pct': blank.mean() * 100})
      .sort_values('n', ascending=False))
print(cited.groupby(year).agg(n='size', suma='sum', srednia='mean', mediana='median',
                              zero=lambda s: s.eq(0).sum()))

# Scenariusze filtrowania (każdy niezależnie od pełnego zbioru)
missing_abstract = df['Abstract'].str.strip().str.lower().isin(['', '[no abstract available]'])
core = ['Authors', 'Title', 'Year', 'Source title', 'DOI', 'Author Keywords', 'Affiliations']
filters = {
    'zera': cited.eq(0),
    'brak DOI': blank['DOI'],
    'brak abstraktu': missing_abstract,
    'brak Author Keywords': blank['Author Keywords'],
    'brak Index Keywords': blank['Index Keywords'],
    'brak obu keywords': blank['Author Keywords'] & blank['Index Keywords'],
    'dowolne puste pole': blank.any(axis=1),
    'pola rdzeniowe': blank[core].any(axis=1) | missing_abstract,
}
for name, remove in filters.items():
    keep = ~remove
    print(f'{name}: pozostałe {keep.sum()}, utracone cytowania {cited[remove].sum()}, '
          f'średnia {cited[keep].mean():.2f}, mediana {cited[keep].median()}')
print('Filtr rdzeniowy - odsetek usuniętych wg typu:',
      (filters['pola rdzeniowe'].groupby(df['Document Type']).mean() * 100).round(1).to_dict())

# Index Keywords: źródło czy typ dokumentu?
ik = blank['Index Keywords']
by_src = df.groupby('Source title')['Index Keywords'].transform(lambda s: s.eq('').mean())
by_type = df.groupby('Document Type')['Index Keywords'].transform(lambda s: s.eq('').mean())
print('Trafność reguły większościowej - źródło:', (ik == (by_src > .5)).mean().round(4),
      '| typ:', (ik == (by_type > .5)).mean().round(4))

# Koncentracja cytowań a wiek kohorty
p99 = cited.quantile(.99)
top1 = cited.ge(p99)
print('Top 1% (>= p99 =', p99, '):', top1.sum(), 'rekordów,', cited[top1].sum(), 'cytowań')
print('Top 1% wg roku:', top1.groupby(year).sum().to_dict())
for y, c in cited.groupby(year):
    if len(c) >= 10:
        q1, q3 = c.quantile([.25, .75])
        print(y, 'próg Tukeya w roczniku:', q3 + 1.5 * (q3 - q1))

# Czas: online-first i heurystyka późnego indeksowania (seria EID)
doi_year = pd.to_numeric(df['DOI'].str.extract(r'\.(20\d\d)\.', expand=False), errors='coerce')
print('Rok w DOI wcześniejszy niż Year:', (doi_year < year).sum())
eid = df['EID'].str.replace('2-s2.0-', '', regex=False).astype(np.int64)
late = year.le(2024) & eid.ge(86_000_000_000)
for y in (2023, 2024):
    m = year.eq(y)
    print(y, 'udział zer - dodane później:', cited[m & late].eq(0).mean().round(3),
          '| pozostałe:', cited[m & ~late].eq(0).mean().round(3))

# Kandydaci na duplikaty - do przeglądu, nie do automatycznego usuwania
def norm(t):
    t = unicodedata.normalize('NFKC', t).lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^\w]+', ' ', t)).strip()

nt = df['Title'].map(norm)
cols = ['Title', 'Year', 'Source title', 'Volume', 'Issue', 'Page start', 'Page end',
        'Authors', 'DOI', 'Cited by', 'EID']
print(df.loc[nt.duplicated(keep=False), cols].assign(k=nt).sort_values('k'))
```

## 13. Pełny wykaz 21 rekordów kluczowych i pliki wynikowe

Poniższy wykaz odpowiada plikowi `scopus_rekordy_kluczowe.csv`. Numery rekordów są pozycjami w źródłowym CSV liczonymi od 1, bez wiersza nagłówka. EID pozwala odszukać publikację niezależnie od kolejności pliku. Jest to celowa selekcja do pogłębionej analizy; inne publikacje również mogą mieć znaczenie.

| Nr | EID | Tytuł | Cytowania | Ocena | Uzasadnienie | Źródło |
| --- | --- | --- | --- | --- | --- | --- |
| 4374 | 2-s2.0-105012397263 | Quantifying large language model usage in scientific papers | 94 | Duplikat techniczny (nadmiarowy) | 94 cytowania, brak DOI, abstraktu, ID autora i afiliacji, tylko pierwszy autor; ten sam tom, zeszyt i strony co rekord 4487. | [Scopus: 2-s2.0-105012397263](https://www.scopus.com/pages/publications/105012397263?origin=resultslist) |
| 4487 | 2-s2.0-105025664623 | Quantifying large language model usage in scientific papers | 0 | Duplikat techniczny (kanoniczny) | Pełne metadane; abstrakt badania 1 121 912 prac; cytowania (94) przypisane do rekordu 4374. | [DOI: 10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8) |
| 8833 | 2-s2.0-85129518189 | You Reap What You Sow: On the Challenges of Bias Evaluation Under Multilingual Settings | 103 | Zachować | Jedyna publikacja z 2022; brak DOI; metodologia wielojęzycznej oceny bias. | [Scopus: 2-s2.0-85129518189](https://www.scopus.com/pages/publications/85129518189?origin=resultslist) |
| 4668 | 2-s2.0-85188101723 | Exploring the factors affecting the adoption AI techniques in higher education: insights from teachers' perspectives on ChatGPT | 202 | Zachować, uzupełnić abstrakt | 202 cytowania; badania adopcji AI przez nauczycieli, treść wyników niedostępna. | [DOI: 10.1108/JRIT-09-2023-0129](https://doi.org/10.1108/JRIT-09-2023-0129) |
| 8685 | 2-s2.0-85153304371 | The CLEAR path: A framework for enhancing information literacy through prompt engineering | 393 | Zachować | Brak obu rodzajów słów kluczowych; CLEAR, kompetencje informacyjne. | [DOI: 10.1016/j.acalib.2023.102720](https://doi.org/10.1016/j.acalib.2023.102720) |
| 8398 | 2-s2.0-85150634370 | Chatting and cheating: Ensuring academic integrity in the era of ChatGPT | 2576 | Zachować | Najwięcej cytowań w eksporcie; integralność akademicka. | [DOI: 10.1080/14703297.2023.2190148](https://doi.org/10.1080/14703297.2023.2190148) |
| 8372 | 2-s2.0-85165281936 | Students’ voices on generative AI: perceptions, benefits, and challenges in higher education | 2514 | Zachować | Badanie 399 studentów; polityki i percepcja GenAI. | [DOI: 10.1186/s41239-023-00411-8](https://doi.org/10.1186/s41239-023-00411-8) |
| 8632 | 2-s2.0-85164110015 | A comprehensive AI policy education framework for university teaching and learning | 1561 | Zachować | Ramy polityki AI; 457 studentów i 180 pracowników. | [DOI: 10.1186/s41239-023-00408-3](https://doi.org/10.1186/s41239-023-00408-3) |
| 2859 | 2-s2.0-105012855686 | GAIDeT (Generative AI Delegation Taxonomy): A taxonomy for humans to delegate tasks to generative artificial intelligence in scientific research and publishing | 102 | Zachować | Taksonomia delegowania AI w badaniach, GAIDeT. | [DOI: 10.1080/08989621.2025.2544331](https://doi.org/10.1080/08989621.2025.2544331) |
| 3 | 2-s2.0-105048545279 | A reproducible statistical evaluation framework for large-sample assessment of AI-generated medical references: cross-platform application of the reference hallucination score | 0 | Priorytet lektury | 3 150 referencji; mała wielkość efektu mimo istotności statystycznej. | [DOI: 10.1186/s12874-026-02906-0](https://doi.org/10.1186/s12874-026-02906-0) |
| 485 | 2-s2.0-105055152167 | Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers | 0 | Priorytet lektury | 500 000 prac, potencjalnie sfabrykowane referencje; precyzja 85,8%. | [DOI: 10.1073/pnas.2623869123](https://doi.org/10.1073/pnas.2623869123) |
| 499 | 2-s2.0-105056834963 | Hallucinated Evidence and Real-World Risk-Physicians' Intent to Act on AI-Generated Abstracts in Emergency Medicine and Trauma Surgery: Cross-Sectional, Vignette-Based Diagnostic Accuracy Study | 0 | Priorytet lektury | 20 lekarzy; intencja działania na podstawie fałszywych abstraktów, nie rzeczywiste działania. | [DOI: 10.2196/91095](https://doi.org/10.2196/91095) |
| 614 | 2-s2.0-105052978673 | LLM Hallucination of Citations in Economics Persists With Web-Enabled Models | 0 | Priorytet lektury | Halucynacje cytowań w ekonomii mimo dostępu modeli do sieci. | [DOI: 10.1002/soej.70069](https://doi.org/10.1002/soej.70069) |
| 204 | 2-s2.0-105054836226 | Who is more likely to use generative AI? Differences among students with and without disabilities across U.S. colleges and universities | 0 | Priorytet lektury | 104 729 studentów, zróżnicowanie użycia AI według niepełnosprawności. | [DOI: 10.1016/j.chbr.2026.101422](https://doi.org/10.1016/j.chbr.2026.101422) |
| 44 | 2-s2.0-105050394673 | Ethical implications of high attrition in AI-based mental health interventions: a systematic review and meta-analysis | 0 | Priorytet lektury | Metaanaliza 39 badań; rezygnacja i brak informacji o jej przyczynach. | [DOI: 10.1186/s12910-026-01510-7](https://doi.org/10.1186/s12910-026-01510-7) |
| 23 | 2-s2.0-105047737686 | A systematic review of the roles of agentic AI in higher education | 0 | Priorytet lektury | Przegląd 48 badań nad agentową AI w szkolnictwie wyższym. | [DOI: 10.1016/j.ssaho.2026.103418](https://doi.org/10.1016/j.ssaho.2026.103418) |
| 214 | 2-s2.0-105055545123 | A retrieval-augmented LLM framework for PRISMA-aligned systematic reviews: a case study on action quality assessment | 0 | Priorytet lektury | PRISMA/RAG: wykrywalność artykułów 71,28%, recall ekstrakcji 85,11%. | [DOI: 10.1007/s00521-026-12546-6](https://doi.org/10.1007/s00521-026-12546-6) |
| 8592 | 2-s2.0-85172909289 | Exploring Large Language Model Interfaces Through Critical and Participatory Design | 0 | Zachować | 0 cytowań i brak DOI; propozycja projektowania partycypacyjnego, nie potwierdzony efekt. | [Scopus: 2-s2.0-85172909289](https://www.scopus.com/pages/publications/85172909289?origin=resultslist) |
| 8687 | 2-s2.0-85176744454 | Disclosure of Support Statement: Increasing student transparency about support from software like ChatGPT | 0 | Zachować | 0 cytowań; pilotaż narzędzia ujawniania wsparcia AI w pracach. | [DOI: 10.54808/IMSCI2023.01.51](https://doi.org/10.54808/IMSCI2023.01.51) |
| 8744 | 2-s2.0-85184998870 | Everything is Just Beginning: ChatGPT in the Educational and Scientific Space of Ukrainian Universities | 0 | Zachować | 0 cytowań; badanie 135 nauczycieli i 428 studentów w Ukrainie. | [DOI: 10.1109/MEES61502.2023.10402441](https://doi.org/10.1109/MEES61502.2023.10402441) |
| 3397 | 2-s2.0-105005838015 | Using AI to help generate disability scholarship | 9 | Zachować, uzupełnić afiliację | Dostępność produkcji wiedzy, perspektywa autora z niepełnosprawnością. | [DOI: 10.1080/09687599.2025.2505870](https://doi.org/10.1080/09687599.2025.2505870) |

W wersji 2 zmieniono ocenę rekordów 4374 i 4487: zamiast „weryfikacja tożsamości” jest to techniczny duplikat, z rekordem kanonicznym 4487 i 94 cytowaniami przeniesionymi z rekordu 4374 (sekcja 5).

**Pliki towarzyszące:**

- `audyt_scopus_8841.csv` (wersja 1) – 8 841 rekordów, 29 kolumn. Wszystkie flagi są poprawne względem eksportu, ale flaga `Pusty_adres_kor_semantycznie` obejmuje także adresy dosłownie puste (1 609 rekordów, nie 14).
- `audyt_scopus_8841_v2.csv` (wersja 2) – 8 841 rekordów, 39 kolumn. Zawiera flagi z wersji 1 z rozdzieloną flagą adresu (`Adres_kor_pusty`, `Adres_kor_tylko_separatory`) oraz nowe kolumny: `IK_brak_w_calym_zrodle_n5`, `Powtorzony_tytul_znormalizowany`, `Duplikat_grupa`, `Duplikat_status`, `Duplikat_rekord_kanoniczny`, `Rekord_nadmiarowy`, `EID_seria`, `Pozne_indeksowanie_heur`, `Rok_DOI_wczesniejszy_niz_Year`, `Percentyl_w_kohorcie_rok_typ`, `Top_1proc_w_kohorcie_rok_typ`. Kolumna `Powtorzony_tytul` z wersji 1 nazywa się teraz `Powtorzony_tytul_dokladny`.
- `scopus_rekordy_kluczowe.csv` – 21 rekordów, 30 kolumn, w tym abstrakty, uzasadnienia i oceny (wersja 1; zmianę oceny dwóch rekordów opisano wyżej).
- `audyt_scopus_v2.py` – skrypt odtwarzający wszystkie liczby wersji 2 i generujący plik v2.

Pliki CSV: UTF-8 BOM, separator średnikowy. Raport Markdown jest niezależny od plików towarzyszących; odtwarzanie obliczeń wymaga oryginalnego eksportu.

## 14. Ograniczenia i wnioski epistemologiczne

### Ograniczenia

- Statystyki obejmują cały dostarczony eksport, ale nie całą bazę Scopus. Nie jest znana kompletność ani pierwotne zapytanie wyszukiwawcze.
- Ocena merytoryczna opiera się na tytułach i dostępnych abstraktach. Nie przeprowadzono niezależnej weryfikacji u wydawców, oceny pełnych tekstów ani replikacji badań. Linki pochodzą z identyfikatorów w eksporcie; nie potwierdzają samodzielnie aktualności rekordów.
- Cytowania są stanem z eksportu, a nie aktualnym stanem na dzień odczytania raportu. Suma cytowań dotyczy rekordów; może uwzględniać konflikty bibliograficzne. Nie jest liczbą unikatowych dokumentów cytujących.
- Nie można potwierdzić przełomowości prac z zerową cytowalnością; wskazano potencjalne znaczenie i priorytety lektury.
- Nie zbudowano rzeczywistej sieci współcytowań ani mapy dziedzin opartej na klasyfikacji ASJC. Taki etap wymaga dodatkowych danych o relacjach cytowań lub niezależnej klasyfikacji tematycznej. Wymienione obszary naukowe są interpretacją treści, nie formalnym przypisaniem do dyscyplin.
- Progi Tukeya, percentyle, kryteria selekcji i warstwy rekomendowane przyjęto na potrzeby audytu. Nie są uniwersalnymi kryteriami wartości naukowej.
- Późne indeksowanie wykryto heurystycznie, na podstawie serii numeracji EID. Eksport nie zawiera daty dodania rekordu do Scopusa, więc flagę `Pozne_indeksowanie_heur` trzeba traktować jako wskazówkę, nie pomiar.
- Klasyfikacja duplikatów (sekcja 10) opiera się wyłącznie na polach eksportu i jest decyzją ekspercką. Statusy „do weryfikacji” i „możliwa publikacja powielona” nie przesądzają o naruszeniu zasad publikacyjnych.
- Rok publikacji online-first wykryto tylko dla DOI zawierających rok (278 rekordów, dolna granica).

### Wniosek epistemologiczny

Należy rozróżniać anomalię reprezentacji (nietypowy zapis), anomalię obserwacji (odstępstwo od rozkładu) i anomalię poznawczą (potencjalny sygnał ograniczeń dotychczasowego modelu wiedzy). Pierwsza wymaga walidacji, druga kontekstualizacji statystycznej, trzecia pogłębionych badań. Te kategorie mogą współwystępować w jednym rekordzie, ale nie wynikają automatycznie jedna z drugiej.

W tradycyjnym modelowaniu anomalia bywa traktowana jako przeszkoda. W mapowaniu nauki może ujawnić ograniczenie samego modelu, np. premiowanie starych publikacji, niedostrzeganie niszowych dyscyplin albo ignorowanie prac niekompletnie indeksowanych. Dlatego czyszczenie danych jest decyzją metodologiczną, a nie wyłącznie operacją techniczną.

**Nie każda anomalia jest błędem danych. Czasami to właśnie anomalia ujawnia błąd w naszym sposobie rozumienia rzeczywistości.**
