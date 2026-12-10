# LAB 03+ | Brak danych, który zmienia historię nauki

**Mapowanie nauki • Data Science • 50–65 minut • praca w parach**

**Plik wejściowy:** `publikacje_braki.csv` (1000 syntetycznych publikacji, 11 kolumn). Pracujcie na kopii. Nie zmieniajcie pliku źródłowego. Identyfikatory, DOI, tytuły i wartości są fikcyjne, przeznaczone wyłącznie do nauki.

## 0. Wprowadzenie prowadzącego (5 min)

> Wyobraźcie sobie, że biblioteka dostaje polecenie: sprawdzić, czy nowy obszar badań zyskuje na znaczeniu. Mamy dwa lata, dwa obszary i tysiąc publikacji. Pierwszy analityk postanawia przygotować idealnie czystą tabelę. Drugi uważa, że brak DOI nie oznacza braku publikacji. Obaj pracują na identycznych danych. Za chwilę sprawdzimy, czy ich raporty opowiedzą tę samą historię. Nie interesuje mnie dziś najładniejsza tabela. Interesuje mnie, która analiza jest uzasadniona.

Nie podawajcie sobie z góry odpowiedzi. Każdy zespół ma obronić wybraną metodę za pomocą liczb.

## 1. Słownik danych i audyt (10 min)

| Kolumna | Znaczenie |
|---|---|
| `publication_id` | syntetyczny identyfikator publikacji |
| `year` | rok publikacji: 2022 lub 2025 |
| `topic` | emerging_AI (nowy temat) lub established (temat ugruntowany) |
| `title` | tytuł |
| `source_type` | typ źródła/metadanych |
| `doi` | syntetyczny DOI; pusta wartość może oznaczać brak przypisania DOI |
| `doi_status` | jawna informacja, czy DOI został przypisany w symulacji |
| `abstract` | abstrakt |
| `citations` | znana liczba cytowań; zero jest wartością, brak oznacza nieznaną liczbę |
| `references` | lista identyfikatorów referencji rozdzielonych średnikiem |
| `reference_status` | known_empty: znana pusta lista; not_exported: lista nieudostępniona; known_nonempty: znana lista niepusta |

**Polecenia:** wczytaj CSV w pandas; wyświetl rozmiar, typy kolumn i 5 pierwszych rekordów. Sprawdź unikalność identyfikatora oraz braki według kolumn (liczba i procent). Policz, ile rekordów ma co najmniej jeden brak. Następnie policz osobno rzeczywiste zera cytowań i nieznane wartości cytowań. Zbadaj, czy częstotliwość braków różni się zależnie od roku, tematu i typu źródła.

Kod startowy:

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('publikacje_braki.csv')
print(df.shape)
print(df.dtypes)
print(df.head())
print(df.isna().sum())
# TODO: procenty, unikalność ID, zera i braki, grupowanie
```

**Pytanie:** Czy puste `references` zawsze oznacza to samo? Czy publikacja bez DOI przestaje być publikacją?

## 2. Eksperyment A: idealna tabela (8 min)

Użyjcie najprostszej procedury czyszczenia:

```python
clean_a = df.dropna().copy()
print(clean_a.shape)
```

Policzcie liczbę odrzuconych rekordów i procent utraty. Zbudujcie tabelę liczebności tematów według lat, następnie tabelę udziałów procentowych wewnątrz każdego roku. Porównajcie udział emerging_AI w 2022 i 2025. Napiszcie jedno zdanie, które powstałoby, gdyby analityk znał wyłącznie oczyszczoną tabelę. Nie nazywajcie go jeszcze wnioskiem o całej nauce.

Wskazówka: `pd.crosstab(clean_a['year'], clean_a['topic'], normalize='index') * 100`.

## 3. Eksperyment B: czyszczenie zgodne z pytaniem badawczym (8 min)

Pytanie brzmi: **czy rośnie udział publikacji sklasyfikowanych jako emerging_AI w dostarczonym korpusie?**

Określcie minimalny zestaw pól potrzebny do odpowiedzi. Zweryfikujcie identyfikatory, rok i temat. Zachowajcie pozostałe niepełne rekordy, jeśli spełniają te warunki. Nie uzupełniajcie fikcyjnym DOI, abstraktem ani cytowaniami. Zachowajcie oryginalną tabelę oraz flagi braków.

```python
clean_b = df.dropna(subset=['publication_id', 'year', 'topic']).copy()
# TODO: sprawdź unikalność ID, dozwolone lata i etykiety tematu
for col in ['doi', 'abstract', 'citations', 'references']:
    clean_b[f'missing_{col}'] = clean_b[col].isna()
```

Ponownie policzcie liczebności, udziały i różnicę w punktach procentowych. Porównajcie A i B na jednym wykresie słupkowym; zaznaczcie mianowniki. Czy kierunek zmiany jest taki sam? Wyjaśnijcie mechanizm różnicy, a nie tylko sam wynik.

## 4. Śledztwo: gdzie zniknęła nauka? (10 min)

Dla każdej kombinacji roku i tematu obliczcie: liczbę pierwotną, liczbę po `dropna()`, liczbę odrzuconych i procent zachowanych rekordów. Zbudujcie wykres retencji (odsetka zachowanych rekordów). Osobno zbadajcie braki w DOI, abstraktach i cytowaniach w grupach `source_type`.

```python
before = df.groupby(['year','topic']).size()
after = clean_a.groupby(['year','topic']).size()
# TODO: połącz wyniki, uwzględnij grupy bez zachowanych rekordów,
#       oblicz utratę i retencję
```

Odpowiedzcie: która grupa została najbardziej zredukowana? Czy przypadkowe braki w danych są wiarygodnym założeniem? Czy na podstawie zależności między brakami a obserwowanymi cechami możemy rozstrzygnąć, że mechanizm to MNAR, czyli zależność od nieobserwowanej wartości? (Uzasadnijcie, czego nie wiemy).

## 5. Trzy zadania, trzy zbiory analityczne (12 min)

Zaprojektujcie osobne widoki danych. Nie usuwajcie publikacji z tabeli nadrzędnej.

### 5A. Cytowania

Obliczcie średnią i medianę znanych cytowań, liczbę obserwacji oraz pokrycie danych dla każdego roku. Porównajcie średnią z naiwnym `fillna(0)`. Czy zero i brak są tym samym? Zwróćcie uwagę, że publikacje z 2022 miały zwykle więcej czasu na zgromadzenie cytowań niż z 2025. Nie interpretujcie różnicy jako dowodu jakości. Średnia znanych wartości nie musi być średnią wszystkich publikacji.

### 5B. Analiza tekstu

Policzcie pokrycie abstraktów według roku i tematu. Zaproponujcie dwie metody: analizę tylko rekordów z abstraktem i analizę wszystkich tytułów (ewentualnie osobny wariant title+abstract). Nie mieszajcie tych reprezentacji bez oceny wrażliwości. Nie każcie AI wymyślać brakujących abstraktów. Opiszcie, czego nie można wnioskować o pełnej treści publikacji wyłącznie z tytułu.

### 5C. Graf cytowań / referencji

Pogrupujcie `reference_status` i policzcie przypadki `known_empty`, `not_exported` i `known_nonempty`. Wytłumaczcie, dlaczego w grafie nieobecność krawędzi z powodu nieudostępnionych referencji nie jest dowodem braku cytowania. Zaproponujcie oznaczenie niepełnych węzłów i raport pokrycia. Zachowajcie w katalogu także publikacje z nieznanymi referencjami. Plik nie zawiera pełnego słownika cytowanych publikacji, więc nie przypisujcie referencjom rzeczywistych autorów ani tytułów.

## 6. Próba odporności (7 min)

Porównajcie cztery reguły selekcji: brak globalnego usuwania, wymagany DOI, wymagany abstrakt, komplet wszystkich kolumn. Obliczcie dla każdej zmianę udziału emerging_AI w punktach procentowych. Zbudujcie tabelę i wykres. Wybierzcie regułę odpowiednią dla pytania o trend i uzasadnijcie ją. Czy reguła odpowiednia dla trendu jest jednocześnie odpowiednia dla analizy abstraktów lub grafu referencji?

## 7. Prompt do ChatGPT (opcjonalna ścieżka)

```text
Pracuj wyłącznie na załączonym pliku publikacje_braki.csv.
Uruchom rzeczywisty kod Python z pandas. Nie usuwaj globalnie
rekordów z brakami, poza osobno oznaczonym eksperymentem kontrolnym dropna().
Zbadaj liczby i odsetki braków wg kolumn, roku, tematu i typu źródła.
Rozróżnij zero cytowań od nieznanej wartości oraz trzy statusy referencji.
Porównaj udział emerging_AI w latach 2022 i 2025 dla czterech reguł
selekcji: wszystkie poprawne rekordy, wymagany DOI, wymagany abstrakt,
pełne przypadki. Pokaż liczniki, mianowniki, zmianę w punktach procentowych
oraz tabelę retencji wg roku i tematu. Zapisz CSV i wykres PNG.
Nie wymyślaj DOI, cytowań ani abstraktów. Oddziel fakty, interpretacje
oraz ograniczenia. Nie deklaruj wykonania obliczeń bez ich uruchomienia.
```

## 8. Co oddajecie (5 min)

- `audit.csv` i `retention.csv` (audyt i retencja).
- `trend_comparison.csv` i wykres porównujący cztery reguły.
- `raport.md` (maks. 300 słów): pytanie, metoda, dwa przeciwstawne wyniki, mechanizm błędu, ograniczenia i rekomendowana polityka braków.
- Kod lub notebook z obliczeniami, możliwy do ponownego uruchomienia.

Ocena /20: audyt 4; obliczenia i mianowniki 5; rozpoznanie błędu selekcji 5; polityka braków dla trzech analiz 4; odtwarzalność 2.

## Pytanie na finał

> Kiedy usuwamy rekord, czy usuwamy jedynie błąd w tabeli, czy czasem także fragment rzeczywistości, który tabela miała reprezentować?
