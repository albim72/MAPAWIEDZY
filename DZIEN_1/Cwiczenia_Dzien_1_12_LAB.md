# MAPOWANIE NAUKI | Laboratorium dnia 1
**8 grudnia 2026 • Biblioteka UŁ • dr Marcin Albiniak**

Cel: przejść od pierwszej rozmowy z AI do odtwarzalnej mapy naukowej. Nie trzeba umieć programować. Pracujemy w pięciu parach; jedna osoba wykonuje czynności, druga zapisuje parametry i wyniki. Zamiana ról po obiedzie.

## Zasady i przygotowanie
- Otwórz ChatGPT i VOSviewer desktop. Jeżeli nie masz narzędzia analizy plików, pracuj w parze lub obserwuj demonstrację trenera.
- Rozpakuj paczkę. Folder `dane` zawiera wyłącznie materiały syntetyczne. Plik `korpus_syntetyczny.csv` ma celowo wprowadzone problemy jakościowe.
- Nie przesyłaj do ChatGPT ani Colab eksportu Scopus/WoS, zrzutów lub wyników objętych ograniczeniami licencji bez potwierdzenia zgody. Rzeczywiste eksporty analizuj lokalnie w VOSviewer. Nie używaj cudzych loginów ani kluczy API.
- Każde zadanie kończy się artefaktem. Zapisuj go w swoim folderze `wyniki`. Zachowaj oryginalne CSV bez zmian.

## Harmonogram pracy
| Godziny | Ćwiczenie / działanie | Czas |
|---|---|---:|
| 09:00–09:20 | Organizacja, PRE przed nauczaniem | 20 min |
| 09:20–09:45 | Wprowadzenie do AI, modeli i tokenów (trener) | 25 min |
| 09:45–10:00 | LAB 01 — pierwsza rozmowa z GPT | 15 min |
| 10:00–10:20 | LAB 02 — kontekst, halucynacje i dowody | 20 min |
| 10:20–10:40 | LAB 03 — Python i biblioteki | 20 min |
| 10:40–11:00 | LAB 04 — od tabeli do grafu | 20 min |
| 11:00–11:15 | Przerwa | 15 min |
| 11:15–11:45 | LAB 05 — pięć typów relacji bibliometrycznych | 30 min |
| 11:45–12:30 | LAB 06 — Scopus: wyszukiwanie i analiza | 45 min |
| 12:30–13:00 | LAB 07 — Web of Science i porównanie | 30 min |
| 13:00–13:30 | LAB 08 — eksport i kontrola metadanych | 30 min |
| 13:30–14:15 | LAB 09 — preprocessing wspierany AI | 45 min |
| 14:15–15:00 | Przerwa | 45 min |
| 15:00–15:45 | LAB 10 — pierwsze mapy w VOSviewer | 45 min |
| 15:45–16:30 | LAB 11 — GPT + Python: własna mapa | 45 min |
| 16:30–16:50 | LAB 12 — porównanie i mini-raport | 20 min |
| 16:50–17:00 | Podsumowanie i zapis wyników | 10 min |

## LAB 01 • Pierwsza rozmowa z AI (15 min)
**Cel:** zauważyć wpływ instrukcji i odbiorcy na odpowiedź. Bez plików.
1. Otwórz nową rozmowę i wpisz: `Co to jest mapowanie nauki?`
2. W tej samej rozmowie wpisz drugi prompt:

```text
Jesteś edukatorem biblioteki akademickiej. Wyjaśnij mapowanie nauki doktorantowi, który nie zna statystyki. Podaj definicję, dwa zastosowania, przykład i jedno ograniczenie. Maksymalnie 150 słów. Nie wymyślaj źródeł.
```
3. Porównaj odpowiedzi. Następnie poproś o wersję dla profesora informatyki oraz o tabelę różnic między mapą cytowań i mapą współautorstwa.
4. Zapisz dwa elementy, które poprawiły jakość odpowiedzi i jeden, którego model nie potwierdził.
**Oddaj:** 2 prompty i 3 obserwacje. **Pytanie:** czy dłuższy prompt zawsze jest lepszy?

## LAB 02 • Kontekst, halucynacje i dowody (20 min)
**Cel:** oddzielać informację podaną w danych od domysłu modelu.
Wklej poniższy fikcyjny materiał do nowej rozmowy:

```text
MATERIAŁ: W pilotażowym badaniu A uczestniczyło 40 studentów. 24 zadeklarowało korzystanie z AI. Nie podano daty, uczelni, autorów ani DOI. Badanie nie porównywało wyników nauczania.
Na podstawie wyłącznie materiału odpowiedz: ilu studentów korzystało z AI, jaki był procent, jaki był DOI, czy AI poprawia wyniki nauczania? Rozdziel: dane źródłowe, obliczenia, informacje niedostępne, hipotezy. Nie uzupełniaj luk.
```
1. Sprawdź wynik ręcznie. 2. Zapytaj o DOI ponownie. 3. Otwórz nową rozmowę, bez materiału, i zadaj pytanie o badanie A. Porównaj. 4. Poproś o poprawę odpowiedzi bez dodawania faktów.
**Oddaj:** tabelę czterech odpowiedzi z oceną: potwierdzone / obliczone / brak danych. **Pytanie:** czy brzmiąca profesjonalnie odpowiedź stanowi dowód?

## LAB 03 • Python i biblioteki: pierwszy kod (20 min)
**Cel:** rozróżnić model językowy od narzędzia wykonującego obliczenia. Załącz `dane/mini_publikacje.csv` do ChatGPT.

```text
Wykonaj rzeczywisty kod Python, nie tylko go napisz. Za pomocą pandas wczytaj załączony CSV. Wyświetl liczbę wierszy i kolumn, nazwy kolumn, 5 pierwszych wierszy. Policz publikacje według roku. Użyj matplotlib do wykresu słupkowego i zapisz PNG. Pokaż wykonany kod oraz wynik. Jeśli nie możesz uruchomić kodu, powiedz to wprost.
```
1. Znajdź w kodzie `import pandas`, `read_csv`, `groupby` lub `value_counts` i `plt`. 2. Porównaj liczbę rekordów z plikiem. 3. Poproś o zmianę wykresu: tylko lata 2024–2026. 4. Poproś o plik z wynikami CSV.
**Oddaj:** wykres, liczba rekordów i jedno zdanie o każdej z bibliotek. **Opcja lokalna:** notebook `01_Python_i_grafy.ipynb`, sekcja A.

## LAB 04 • Od tabeli do grafu (20 min)
**Cel:** zrozumieć, co liczy program, zanim zobaczymy mapę. Dane: `mini_publikacje.csv`.
1. Na kartce wypisz autorów A–E oraz pary współautorów z każdego dokumentu. Nie licz autora z samym sobą.
2. Zbuduj tabelę dokument–termin (0/1) dla AI, education, ethics, library. Oblicz ręcznie liczbę wspólnych wystąpień AI i education.
3. Poproś GPT o wykonanie tego samego w Pythonie, a nie odgadnięcie wyniku.

```text
Wczytaj mini_publikacje.csv. Rozdziel autorów i słowa kluczowe po średniku. Użyj itertools.combinations i NetworkX do grafu współautorstwa; każda wspólna publikacja zwiększa wagę krawędzi o 1. Użyj pandas i NumPy do binarnej macierzy dokument–termin M i oblicz M.T @ M. Pokaż obie macierze, listę krawędzi i wykres grafu. Zinterpretuj przekątną i elementy poza przekątną. Nie traktuj danych jako realnych badań.
```
**Oddaj:** ręczny i obliczony wynik oraz wskazanie ewentualnej różnicy. Notebook sekcja B.

## LAB 05 • Pięć map, pięć pytań (30 min)
**Cel:** dobrać relację do pytania badawczego. Pracuj na mini danych. P1 cytuje R1,R2; P2 cytuje R1,R3; P3 cytuje R2,R3; P4 cytuje R2; P5 cytuje R1,R4.
1. Zaznacz relacje współautorstwa A–B i B–C. 2. Narysuj kierunkowe cytowania P1→R1 oraz P1→R2. 3. Zidentyfikuj parę współcytowanych źródeł przez P1. 4. Policz wspólne referencje P1 i P2. 5. Zidentyfikuj parę pojęć współwystępujących w P5.
6. Dobierz mapę do pytań: kto z kim publikuje? które źródła są cytowane razem? jakie prace mają wspólną bibliografię? jakie terminy występują razem? kto kogo cytuje?
7. Sprawdź rozwiązanie w GPT, wklejając wyłącznie fikcyjne dane. Poproś o rozdzielenie relacji skierowanych i nieskierowanych.
**Oddaj:** 5 diagramów i dopasowanie pytań do metod. Notebook sekcja C (opcjonalna).

## LAB 06 • Scopus: od pytania do wyników (45 min)
**Cel:** przygotować reprodukowalną strategię wyszukiwania. Na początku poproś trenera o pokaz dostępu. Otwórz https://inter.lib.uni.lodz.pl/alt_zasoby/ i wybierz Scopus; użyj dostępu odpowiedniego dla Twojej sieci. Konto osobiste Elsevier może być potrzebne do eksportu (trener potwierdził ten wymóg podczas własnego testu).
1. W `Advanced document search` wklej:

```text
TITLE-ABS-KEY(("generative AI" OR "ChatGPT" OR "large language model*") AND "higher education") AND PUBYEAR > 2022 AND PUBYEAR < 2027
```
2. Kliknij Search. Zapisz datę, liczbę wyników, zapytanie i filtry. Trener uzyskał 6690 wyników w swoim teście 8.12.2026; bieżąca liczba może się różnić.
3. Otwórz 3 rekordy. Zanotuj: czy trafienie rzeczywiście dotyczy tematu, gdzie występuje szukany termin, czy jest DOI, czy jest abstrakt.
4. Otwórz `Analyze results`, jeśli działa. Sprawdź lata, typy dokumentów, dziedziny i afiliacje. Jeżeli funkcja nie działa, skorzystaj z filtrów listy wyników.
5. Zmień `higher education` na `academic librar*`, zachowując lata i pozostałe warunki. Zapisz różnicę w liczbie wyników i oceń 3 rekordy.
6. Poproś GPT o propozycję trzeciego zapytania (bez wklejania danych z bazy), które zwiększa precyzję; samodzielnie sprawdź jego składnię w Scopus.
**Oddaj:** dziennik dwóch wyszukiwań i uzasadnienie wyboru jednego z nich. Nie oceniaj jakości naukowców po samych liczbach publikacji.

## LAB 07 • Web of Science: to samo pytanie, inne źródło (30 min)
**Cel:** zauważyć różnicę pokrycia baz i pól wyszukiwania.
1. Z listy BUŁ wejdź do Web of Science; wybierz Core Collection i wyszukiwanie zaawansowane.
2. Wpisz `TS=(("generative AI" OR "ChatGPT" OR "large language model*") AND "higher education") AND PY=(2023-2026)`.
3. Zapisz zakres indeksów, liczbę wyników, filtry i datę. Sprawdź trzy DOI i czy występują w Scopus. Porównaj. TS obejmuje m.in. Keywords Plus, więc nie jest dokładnym odpowiednikiem TITLE-ABS-KEY.
4. Jeśli brak dostępu, odnotuj to. Zamiast tego przeprowadź demonstrację w publicznym interfejsie OpenAlex (https://openalex.org/): wyszukaj `generative AI higher education`, ustaw lata 2023–2026, zapisz różnice. Wyniki nie muszą odpowiadać składni Scopus. Opcjonalnie otwórz https://api.crossref.org/works?query=generative%20AI&rows=3 i znajdź pola DOI i title w JSON (jeśli sieć działa).
**Oddaj:** porównanie w tabeli: baza, zapytanie, lata, liczba, pola, ograniczenie. Nie wpisuj fikcyjnych liczebności.

## LAB 08 • Eksport CSV i audyt zawartości (30 min)
**Cel:** wybrać pola potrzebne do konkretnej mapy. Rzeczywisty plik pozostaje na komputerze.
1. W Scopus wybierz rekordy (na warsztat np. 100–300 z zapisanego sortowania; pełny zbiór tylko jeśli licencja pozwala). Kliknij `Export` → CSV. Jeśli wymaga konta Elsevier, zaloguj się własnym kontem.
2. Zaznacz Citation information, Affiliations, Abstract, Author keywords, Indexed keywords oraz `Include references` (ostatnia pozycja w Other information). Wyłącz `Truncate to optimize for Excel`, jeżeli opcja jest dostępna. Zapisz oryginał. Nie zaznaczaj przypadkowych niepotrzebnych danych kontaktowych.
3. Otwórz kopię lokalnie w edytorze tekstu lub lokalnym Pythonie. Sprawdź nagłówki i przykładowe niepuste wartości; nie zapisuj oryginału przez Excel. Notebook sekcja D daje opcjonalny lokalny audyt nagłówków.
4. Połącz pola z analizami: Authors → współautorstwo; Affiliations → instytucje; Author keywords → współwystępowanie; References → cytowania, współcytowania i sprzężenia (w zależności od formatu i rozpoznania danych).
5. Jeśli WoS działa, eksport próbki: Plain Text / Full Record and Cited References. Nie łącz surowych formatów przez proste sklejenie.
**Oddaj:** nazwa pliku, format, zakres, nagłówki wymaganych pól, brakujące pola. **Awaria:** gotowa para plików `vos_map_5.txt` i `vos_network_5.txt` (sieć syntetyczna, nie eksport Scopus).

## LAB 09 • Preprocessing wspierany przez GPT (45 min)
**Cel:** kontrolować jakość danych, nie pozwalać AI wymyślać braków. Wgraj `dane/korpus_syntetyczny.csv` (nie rzeczywisty eksport).

```text
Wykonaj audyt danych w Pythonie (pandas). Policz wiersze, kolumny, braki według pól i duplikaty po tytule po strip i casefold. Pokaż kandydatów na duplikaty. Zaproponuj słownik normalizacji słów kluczowych, ale nie scalaj nazwisk ani instytucji bez dowodów. Nie uzupełniaj DOI, cytowań ani referencji wymyślonymi wartościami. Po zatwierdzeniu reguł zapisz cleaned.csv i raport zmian z liczebnościami przed/po.
```
1. Zatwierdź wyłącznie regułę deduplikacji tytułów dla tego fikcyjnego zbioru; w prawdziwych danych najpierw sprawdza się DOI/EID i zgodność metadanych.
2. Znormalizuj wielkość liter i białe znaki w słowach kluczowych. Nie ujednolicaj AI i generative AI jako synonimów. Zaproponuj słownik ręcznie, bez automatycznych ryzykownych scaleń.
3. Zostaw brakujące dane jako braki; oceń konsekwencje dla różnych map. Porównaj tabelę przed/po.
4. Zapisz raport i plik. Notebook sekcja E pokazuje rozwiązanie referencyjne.
**Oddaj:** raport braków, kandydatów na duplikaty, liczbę wierszy przed i po, cleaned.csv i trzy reguły jakości.

## LAB 10 • VOSviewer: mapa rzeczywista (45 min)
**Cel:** zbudować mapę i zrozumieć wpływ selekcji.
1. Uruchom VOSviewer desktop. `Create` → `Create a map based on bibliographic data` → Next → `Read data from bibliographic database files` → Next → Scopus → Browse → wybierz oryginalny CSV.
2. Wybierz `Co-authorship` → `Authors` → `Full counting` → Next. Ustaw minimum dokumentów 5, minimum cytowań 0 (jeśli dostępne). Zanotuj limit autorów w dokumencie, np. 25. Zatwierdź listę; zanotuj, czy wybrano największą spójną składową. Finish.
3. Zapisz liczbę Items, Clusters, Links i Total link strength z dolnego paska. Wskaż 2 autorów i relację. W menu Weights wybierz Documents, potem Total link strength; obserwuj różnicę.
4. Przełącz Network / Overlay / Density. W overlay sprawdź konkretną zmienną legendy, np. średni rok publikacji, jeśli jest dostępna. Zapisz screenshot lokalnie.
5. Powtórz z minimum 2 dokumentami, zachowując pozostałe parametry. Porównaj liczebności i strukturę. Nie nazywaj krawędzi dowodem jakości badań.
6. Jeżeli dostępne są słowa kluczowe, zbuduj `Co-occurrence` → `Author keywords` → Full counting → minimum wystąpień 10, następnie 5. Zapisz obie mapy. Jeśli opcja wyszarzona, wróć do LAB 08 albo zastosuj gotową sieć syntetyczną.
**Awaria:** File → Open → VOSviewer map and network files → wskaż `dane/vos_map_5.txt` i `dane/vos_network_5.txt`. To graf terminów syntetycznych. Zmieniaj widok lub wczytaj parę z końcówką 10; te pliki zmieniają próg krawędzi, a nie częstość terminu. Jeśli aplikacja niedostępna, obejrzyj `dane/mapa.png`.
**Oddaj:** 2 mapy i tabelę parametrów. Realne dane i zrzuty pozostają lokalnie, jeśli licencja nie dopuszcza transferu.

## LAB 11 • GPT + Python: własna mapa (45 min)
**Cel:** zobaczyć, jak AI uruchamia narzędzia obliczeniowe. Wgraj syntetyczny `cleaned.csv` z LAB 09 albo `korpus_syntetyczny.csv`.

```text
Wykonaj kod Python, użyj pandas, itertools, NetworkX, NumPy i matplotlib. Zbadaj strukturę pliku; usuń duplikaty po znormalizowanym tytule tylko dla tego syntetycznego zbioru. Rozdziel autorów i słowa kluczowe po średniku. Zbuduj dwa ważone grafy: współautorstwa i współwystępowania słów kluczowych. Dla każdej pary zwiększ wagę raz na dokument. Policz liczbę węzłów, krawędzi, stopień, siłę węzła i betweenness centrality (nieważona). Wykryj społeczności Louvain z seed=42, jeśli biblioteka obsługuje tę metodę. Dla grafu terminów porównaj minimalną liczbę wystąpień terminu 3, 5 i 10, zachowując krawędzie o wadze co najmniej 1. Pokaż kod, tabele wynikowe, wykres i pliki do pobrania. Wyraźnie zaznacz, że to dane syntetyczne. Nie udawaj wykonania kodu, jeśli narzędzie nie jest dostępne.
```
1. Porównaj z ręcznym mechanizmem LAB 04. 2. Sprawdź wybraną krawędź z tabelą dokumentów, np. `assessment` i `generative ai`. 3. Wybierz 3 terminy z jednego klastra i poproś o jego nazwę z zastrzeżeniem, że jest to hipoteza interpretacyjna. 4. Zapytaj o różnicę między progiem wystąpień terminu a progiem wagi krawędzi. 5. Opcjonalnie uruchom notebook lokalny, sekcja F.
**Oddaj:** dwa wykresy, tabela progów, ranking oraz 3 obserwacje liczbowe i 2 hipotezy. VOSviewer i NetworkX mogą dać różne wyniki z powodu różnych algorytmów, normalizacji i progów.

## LAB 12 • Mini-raport: od mapy do decyzji (20 min)
**Cel:** połączyć wszystkie etapy. Każda para wybiera temat: AI w bibliotekach; AI literacy; etyka AI; AI w ocenianiu studentów; AI w dydaktyce akademickiej. Użyj dotychczasowych wyników; nie rozpoczynaj długiego nowego eksportu.
Przygotuj 1 stronę: pytanie, baza i data, strategia i filtry, wybrana mapa, jednostka, progi, 3 obserwacje, 2 hipotezy, 2 ograniczenia i następny krok. Jeśli wnioski pochodzą z syntetycznego zbioru, podpisz je jako demonstrację. Jeśli porównujesz rzeczywistą mapę i mapę syntetyczną, porównuj metodę, nie wnioski o nauce.
**Oddaj:** mini-raport i 60-sekundową prezentację pary. Na koniec: wskaż jedną rzecz, którą zrobił algorytm, jedną, którą zrobił GPT, i jedną, za którą odpowiada człowiek.
