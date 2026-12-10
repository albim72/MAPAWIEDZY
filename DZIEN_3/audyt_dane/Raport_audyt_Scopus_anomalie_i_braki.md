# Audyt jakości danych bibliometrycznych Scopus
## Anomalie, braki danych, wartości zerowe i ich znaczenie naukowe

**Raport analityczno-metodologiczny | 10 grudnia 2026 r.**  
**Źródło:** eksport Scopus z 9 grudnia 2026 r. (`export_a93d3fae-2d76-4b6e-b823-4d3815f08d35_2026-12-09T113900.987400583.csv`, w archiwum ZIP).  
**Metoda:** obliczenia Python/pandas na pełnym zbiorze; analiza merytoryczna wybranych tytułów i abstraktów. Dane źródłowe pozostawiono bez zmian.

## Streszczenie wykonawcze

Zbiór obejmuje 8 841 rekordów i 33 kolumny. Zawiera 141 045 cytowań, 63 444 dosłownie puste pola i 3 432 publikacje bez cytowań. Żaden rekord nie jest kompletny we wszystkich 33 polach. Usunięcie wszystkich niekompletnych rekordów zniszczyłoby zatem cały zbiór. Usunięcie publikacji bez cytowań podniosłoby średnią cytowalność z 15,95 do 26,08, czyli o 63,45%, bez zmiany ani jednego cytowania.

Szczególnie istotne jest rozróżnienie pomiędzy anomalią techniczną, naturalnym brakiem strukturalnym, odstępstwem statystycznym i potencjalnym sygnałem rozwoju nauki. Zero cytowań nie jest brakiem danych, a wysoka cytowalność nie jest dowodem poprawności metodologicznej. Wśród rekordów niekompletnych i niecytowanych zidentyfikowano prace dotyczące integralności nauki, automatyzacji przeglądów systematycznych, ryzyka halucynacji w medycynie, dostępności AI i nierówności w procesie produkcji wiedzy.

**Decyzja nadrzędna:** zachować wszystkie rekordy w warstwie źródłowej; nadawać flagi jakości i podejmować decyzje zależnie od celu analizy. Nie stosować automatycznego `dropna()` ani eliminacji obserwacji odstających.

## 1. Charakterystyka zbioru

| Wskaźnik | Wartość |
| --- | --- |
| Rekordy | 8 841 |
| Kolumny | 33 |
| Komórki | 291 753 |
| Puste komórki | 63 444 |
| Udział pustych komórek | 21,75% |
| Cytowania łącznie | 141 045 |
| Okres | 2022–2026 |
| Zero cytowań | 3 432 (38,82%) |
| Unikatowe EID | 8 841 |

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

### 2.3. Braki strukturalne a techniczne

- **PubMed ID (93,90% pustych):** naturalny brak w wielu dyscyplinach poza zakresem PubMed. Nie jest sam w sobie dowodem błędu ani nieobecności w PubMed.
- **CODEN, ISBN, ISSN, Editors:** stosowalność zależy od typu i źródła dokumentu; brak może być normalny. Nie imputować fikcyjnych identyfikatorów.
- **Page start, Page end, Art. No.:** 2 822 publikacje bez obu numerów stron mają numer artykułu. To alternatywny mechanizm identyfikacji, nie usterka. W 1 330 przypadkach nie ma żadnego z tych trzech pól; sprawdzić status publikacji, źródło i format.
- **Open Access:** puste pole oznacza nieznany lub niewykazany status w eksporcie, nie automatycznie zamknięty dostęp.
- **DOI:** brak nie oznacza nieistnienia pracy; identyfikować przez EID, tytuł, autorów i źródło.
- **Abstract:** znacznik braku abstraktu nie jest treścią abstraktu. Nie tworzyć streszczenia na podstawie samego tytułu jako rzekomego tekstu źródłowego.
- **Affiliations i Author(s) ID:** braki ograniczają mapowanie instytucji i autorów, ale nie unieważniają publikacji.
- **Author Keywords i Index Keywords:** dwa odmienne źródła słów kluczowych, których braki mogą zależeć od praktyk autorów, czasopism i indeksowania.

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

Porównanie roczników bez normalizacji może faworyzować starsze publikacje. Usuwanie zer wyklucza najnowsze kierunki, w tym obszary, które mogą nie mieć jeszcze ugruntowanych sieci cytowań.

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

Usunięcie zer powoduje sztuczny wzrost średniej o 63,45%. Usunięcie rekordów bez indeksowanych słów kluczowych usuwa 89 879 cytowań. Usunięcie dowolnego niekompletnego rekordu pozostawia zbiór pusty: w każdym rekordzie co najmniej dwa pola są puste, mediana liczby pustych pól wynosi siedem, maksimum 16.

### 4.1. Zależność braków od rodzaju dokumentu

| Typ | N | Brak DOI | Brak Author Keywords | Brak Index Keywords | Brak obu Keywords |
| --- | --- | --- | --- | --- | --- |
| Article | 5 576 | 1,65% | 5,15% | 73,78% | 2,83% |
| Conference paper | 2 698 | 9,86% | 7,75% | 7,19% | 0,93% |
| Review | 567 | 0,18% | 4,94% | 57,85% | 1,59% |

Brak DOI występuje częściej w publikacjach konferencyjnych, a brak indeksowanych słów kluczowych w artykułach i przeglądach. Wskazuje to na zależność braków od obserwowanych cech dokumentów; założenie MCAR (Missing Completely At Random) jest wątpliwe. Sam rozkład braków nie pozwala definitywnie rozróżnić MAR (Missing At Random) i MNAR (Missing Not At Random). Nie należy zakładać mechanizmu MNAR wyłącznie na podstawie wysokiego odsetka braków.

## 5. Najważniejszy przypadek: tożsamość publikacji i rozbieżność cytowań

**Quantifying large language model usage in scientific papers**, Nature Human Behaviour, 2025.

| Pole | Rekord A | Rekord B |
| --- | --- | --- |
| EID | 2-s2.0-105012397263 | 2-s2.0-105025664623 |
| Year | 2025 | 2025 |
| Source title | Nature Human Behaviour | Nature Human Behaviour |
| Cited by | 94 | 0 |
| DOI | (puste) | 10.1038/s41562-025-02273-8 |
| Author(s) ID | (puste) | 59638464900; 58954058200; 57209060863; 57189950866; 57310089600; 57552407600; 57209896240; 60013700600; 59820874700; 57191036750; 56145767700; 57206534134; 35280197500; 26326649300 |
| Affiliations | (puste) | Department of Computer Science, Stanford University, Stanford, CA, United States; Department of Electrical Engineering, Stanford University, Stanford, CA, United States; Graduate School of Education, Stanford University, Stanford, CA, United States; Department of Statistics, Stanford University, Stanford, CA, United States; Department of Computer Science, University of California, Santa Barbara, Santa Barbara, CA, United States; Goizueta Business School, Emory University, Atlanta, GA, United States; Department of Biomedical Data Science, Stanford University, Stanford, CA, United States; Department of Linguistics, Stanford University, Stanford, CA, United States |
| Language of Original Document | undefined | English |
| Publication Stage | Final | Final |

Abstrakt rekordu A: `[No abstract available]`. Rekord B posiada abstrakt i DOI [10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8).

Według abstraktu badanie obejmuje 1 121 912 preprintów i publikacji z okresu styczeń 2020 – wrzesień 2024. Na podstawie zmian częstości słów autorzy oszacowali udział treści modyfikowanych przez LLM: do 22% dla informatyki oraz do 9% dla matematyki i portfolio Nature. Nie jest to bezpośrednio zmierzony odsetek publikacji napisanych przez AI.

**Anomalia:** jeden rekord posiada 94 cytowania, ale niekompletne metadane; drugi ma zero cytowań i kompletniejszy opis. Tytuł, rok i źródło są identyczne, EID różne. Eliminacja braków oraz zer mogłaby usunąć oba rekordy. Możliwa jest niespójność indeksowania, wariant rekordu lub inna relacja bibliograficzna; bez weryfikacji nie można przesądzać ich tożsamości.

**Rekomendacja:** zachować oba rekordy źródłowe, zweryfikować u wydawcy i w Scopusie, odnotować relację i ewentualnie zbudować rekord kanoniczny. Nie sumować automatycznie cytowań.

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

Rozkład jest silnie prawostronnie asymetryczny. Górna granica Tukeya Q3 + 1,5 × IQR wynosi 20 cytowań. Powyżej tej granicy znajduje się 1 243 publikacji. Najwyżej cytowane 89 rekordów (około 1% zbioru) skupia 46 927 cytowań (33,27% sumy). Nie są to automatycznie błędne rekordy; ich usunięcie zniekształciłoby mapę oddziaływania naukowego.

### 6.1. Pięć najwyżej cytowanych publikacji

| Tytuł i identyfikator | Rok | Cytowania | Znaczenie |
| --- | --- | --- | --- |
| Chatting and cheating: Ensuring academic integrity in the era of ChatGPT — [DOI: 10.1080/14703297.2023.2190148](https://doi.org/10.1080/14703297.2023.2190148) | 2024 | 2 576 | Integralność akademicka i ocenianie. |
| Students’ voices on generative AI: perceptions, benefits, and challenges in higher education — [DOI: 10.1186/s41239-023-00411-8](https://doi.org/10.1186/s41239-023-00411-8) | 2023 | 2 514 | Perspektywa 399 studentów i projektowanie polityki GenAI. |
| ChatGPT: A comprehensive review on background, applications, key challenges, bias, ethics, limitations and future scope — [DOI: 10.1016/j.iotcps.2023.04.003](https://doi.org/10.1016/j.iotcps.2023.04.003) | 2023 | 2 362 | Technologia, zastosowania, ograniczenia i etyka AI. |
| ChatGPT: Bullshit spewer or the end of traditional assessments in higher education? — [DOI: 10.37074/jalt.2023.6.1.9](https://doi.org/10.37074/jalt.2023.6.1.9) | 2023 | 1 728 | Konsekwencje generatywnej AI dla tradycyjnego oceniania. |
| A comprehensive AI policy education framework for university teaching and learning — [DOI: 10.1186/s41239-023-00408-3](https://doi.org/10.1186/s41239-023-00408-3) | 2023 | 1 561 | Ramy polityki AI; 457 studentów i 180 pracowników w badaniu. |

Wysokie oddziaływanie cytowaniowe nie dowodzi jakości metodologicznej, pozytywnego wpływu ani prawdziwości tez. Cytowania mogą mieć także charakter krytyczny.

### 6.2. Normalizacja względem roku i typu dokumentu

Poniżej progi 99. percentyla obliczone wewnątrz grup. W bardzo małych grupach wartości mają ograniczoną wartość interpretacyjną; nie należy traktować ich jako stabilnych norm dyscyplinarnych.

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

Poniższe osiem prac ma zero cytowań w badanym eksporcie. Wybrane zostały celowo na podstawie treści i związku z procesami naukowymi, nie na podstawie zweryfikowanego przyszłego wpływu. Wszystkie liczby odnoszą się do deklaracji autorów w abstraktach; nie przeprowadzono niezależnej replikacji ani oceny pełnego tekstu.

### 7.1. Integralność nauki

**Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers**

2026 | Proceedings of the National Academy of Sciences of the United States of America | 0 cytowań | rekord 485 | 2-s2.0-105055152167 | [DOI: 10.1073/pnas.2623869123](https://doi.org/10.1073/pnas.2623869123)

**Wyniki deklarowane w abstrakcie:** Badanie 500 000 publikacji; 1 135 referencji sklasyfikowanych jako sfabrykowane; deklarowana precyzja 85,8%. Częstotliwość publikacji z potencjalnie sfabrykowanymi referencjami: 6,3 na 10 tys. w 2023 r. oraz 23 w I kwartale 2026 r.

**Potencjalne znaczenie:** Kontrola bibliografii, weryfikacja źródeł, recenzowanie. Klasyfikacja ma ograniczoną precyzję; nie utożsamiać wszystkich wskazań z potwierdzonymi przypadkami.

**Decyzja:** zachować; priorytet lektury pełnego tekstu.

### 7.2. Medycyna i bezpieczeństwo

**Hallucinated Evidence and Real-World Risk-Physicians' Intent to Act on AI-Generated Abstracts in Emergency Medicine and Trauma Surgery: Cross-Sectional, Vignette-Based Diagnostic Accuracy Study**

2026 | Journal of medical Internet research | 0 cytowań | rekord 499 | 2-s2.0-105056834963 | [DOI: 10.2196/91095](https://doi.org/10.2196/91095)

**Wyniki deklarowane w abstrakcie:** 20 lekarzy, 80 ocen abstraktów; w 23/40 ocen fałszywych abstraktów deklarowano zamiar działania (57,5%).

**Potencjalne znaczenie:** Bezpieczeństwo pacjentów i ocena dowodów. Mała próba; deklarowana intencja nie jest rzeczywistą procedurą kliniczną.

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

**Wyniki deklarowane w abstrakcie:** Metaanaliza 39 badań; szacowany odsetek rezygnacji 17,04%; 9,25% dla GenAI oraz 23,12% dla systemów wyszukiwawczych. Brakuje jakościowych informacji o przyczynach rezygnacji.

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

| Nr rekordu | Tytuł | Typ | Identyfikator |
| --- | --- | --- | --- |
| 8504 | Prototyping a Virtual Tutor with Modular Teaching Styles | Conference paper | [DOI: 10.18420/delfi2023-56](https://doi.org/10.18420/delfi2023-56) |
| 8550 | TEACHING ENGINEERING COURSES IN THE DIGITAL TRANSFORMATION ERA | Conference paper | [DOI: 10.1115/IMECE2023-114307](https://doi.org/10.1115/IMECE2023-114307) |
| 8551 | Assessing the use of ChatGPT for learning new languages in the higher education sector | Conference paper | [Scopus: 2-s2.0-85192881615](https://www.scopus.com/pages/publications/85192881615?origin=resultslist) |
| 8552 | Collaborative approach in the programme design and development - A case study in a Postgraduate Certificate in Computer and Information Sciences | Conference paper | [DOI: 10.14742/apubs.2023.495](https://doi.org/10.14742/apubs.2023.495) |
| 8592 | Exploring Large Language Model Interfaces Through Critical and Participatory Design | Conference paper | [Scopus: 2-s2.0-85172909289](https://www.scopus.com/pages/publications/85172909289?origin=resultslist) |
| 8605 | Knowledge Acquisition from Student Lecture Reflection Data: Leveraging Large Language Models and Tacit Knowledge | Conference paper | [DOI: 10.1109/AIRoSIP58759.2023.10873911](https://doi.org/10.1109/AIRoSIP58759.2023.10873911) |
| 8687 | Disclosure of Support Statement: Increasing student transparency about support from software like ChatGPT | Conference paper | [DOI: 10.54808/IMSCI2023.01.51](https://doi.org/10.54808/IMSCI2023.01.51) |
| 8744 | Everything is Just Beginning: ChatGPT in the Educational and Scientific Space of Ukrainian Universities | Conference paper | [DOI: 10.1109/MEES61502.2023.10402441](https://doi.org/10.1109/MEES61502.2023.10402441) |
| 8763 | GENERATIVE AI: CHALLENGES TO ACADEMIC QUALITY; [ГЕНЕРАТИВТІ ЖИ: АКАДЕМИЯЛЫҚ САПА МӘСЕЛЕЛЕРІ]; [ГЕНЕРАТИВНЫЙ ИИ: ПРОБЛЕМЫ АКАДЕМИЧЕСКОГО КАЧЕСТВА] | Article | [DOI: 10.55452/1998-6688-2023-20-3-17-25](https://doi.org/10.55452/1998-6688-2023-20-3-17-25) |
| 8796 | ChatGPT and Generative AIs: What It Means for Academic Assessments | Conference paper | [Scopus: 2-s2.0-85173055060](https://www.scopus.com/pages/publications/85173055060?origin=resultslist) |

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

Usunięcie jedynej publikacji z 2022 r. z powodu braku DOI wyeliminowałoby cały ten rok z mapy badanego obszaru. Usunięcie pracy CLEAR z powodu braku słów kluczowych wyklucza 393 cytowania i potencjalnie ważny węzeł kompetencji informacyjnych. Warto rozważyć ekstrakcję terminów z tytułu i abstraktu do osobnej, jawnie oznaczonej warstwy danych pochodnych.

## 10. Potencjalne duplikaty i konflikty metadanych

Brak powtarzających się EID nie gwarantuje braku duplikatów bibliograficznych. Wykryto dwie pary rekordów z identycznym niepustym DOI oraz 11 grup z identycznym tytułem po zignorowaniu wielkości liter (22 rekordy).

| Nr | Tytuł | Rok | Cytowania | Źródło | DOI | EID |
| --- | --- | --- | --- | --- | --- | --- |
| 5239 | Academic Advising Chatbot Powered with AI Agent | 2025 | 13 | ACMSE 2025 - Proceedings of the 2025 ACM Southeast Conference | 10.1145/3696673.3723065 | 2-s2.0-105007411907 |
| 1729 | Academic Advising Chatbot Powered with AI Agent | 2026 | 3 | Proceedings of the 2025 ACM Southeast Conference, ACMSE 2025 | 10.1145/3696673.3723065 | 2-s2.0-105038650296 |
| 6468 | Generative artificial intelligence in ophthalmology research writing: A comprehensive review of applications, detection tools, and ethical considerations | 2025 | 0 | Saudi Journal of Ophthalmology | 10.4103/tjo.TJO-D-25-00072 | 2-s2.0-105050541022 |
| 2669 | Generative artificial intelligence in ophthalmology research writing: A comprehensive review of applications, detection tools, and ethical considerations | 2026 | 1 | Taiwan Journal of Ophthalmology | 10.4103/tjo.TJO-D-25-00072 | 2-s2.0-105034083644 |

W pierwszej parze różnią się roczniki i wariant nazwy materiałów konferencyjnych; w drugiej roczniki oraz nazwy czasopism. Są to konflikty wymagające weryfikacji, nie przesłanki do automatycznego usuwania.

### 10.1. Wszystkie grupy powtórzonych tytułów

| Nr | Tytuł | Rok | Cytowania | DOI | EID |
| --- | --- | --- | --- | --- | --- |
| 1729 | Academic Advising Chatbot Powered with AI Agent | 2026 | 3 | 10.1145/3696673.3723065 | 2-s2.0-105038650296 |
| 5239 | Academic Advising Chatbot Powered with AI Agent | 2025 | 13 | 10.1145/3696673.3723065 | 2-s2.0-105007411907 |
| 8325 | Adaptive Shift of Education Teaching in Colleges and Universities based on Generative Artificial Intelligence Scene | 2024 | 0 | 10.1109/QIQC63873.2024.00015 | 2-s2.0-105046622329 |
| 6277 | Adaptive shift of education teaching in colleges and universities based on generative artificial intelligence scene | 2025 | 0 | 10.1117/12.3072010 | 2-s2.0-105013077283 |
| 7824 | AI-Augmented Advising: A Comparative Study of GPT-4 and Advisor-based Major Recommendations | 2024 | 6 | (brak) | 2-s2.0-85203827895 |
| 5928 | AI-Augmented Advising: A Comparative Study of GPT-4 and Advisor-Based Major Recommendations | 2025 | 18 | 10.18608/jla.2025.8593 | 2-s2.0-105001802912 |
| 8263 | Decoding GenAI-assisted Academic Writing Processes: Insights from Lag Sequential and Epistemic Network Analyses | 2024 | 0 | (brak) | 2-s2.0-105057014074 |
| 8172 | Decoding GenAI-assisted Academic Writing Processes: Insights from Lag Sequential and Epistemic Network Analyses | 2024 | 5 | (brak) | 2-s2.0-105026555981 |
| 2669 | Generative artificial intelligence in ophthalmology research writing: A comprehensive review of applications, detection tools, and ethical considerations | 2026 | 1 | 10.4103/tjo.TJO-D-25-00072 | 2-s2.0-105034083644 |
| 6468 | Generative artificial intelligence in ophthalmology research writing: A comprehensive review of applications, detection tools, and ethical considerations | 2025 | 0 | 10.4103/tjo.TJO-D-25-00072 | 2-s2.0-105050541022 |
| 5996 | Integrating Open-Source LLMs with Retrieval-Augmented Generation for Obstetrics and Gynecology Domain | 2025 | 1 | 10.1109/NGISE64126.2025.11085188 | 2-s2.0-105013687226 |
| 5850 | Integrating Open-Source LLMs with Retrieval-Augmented Generation for Obstetrics and Gynecology Domain | 2025 | 2 | 10.1109/SCEECS64059.2025.10940324 | 2-s2.0-105002708212 |
| 8602 | Navigating the Terrain of Large Language Models in Higher Education- A systematic literature review | 2023 | 1 | (brak) | 2-s2.0-85192556816 |
| 8733 | Navigating the Terrain of Large Language Models in Higher Education- A systematic literature review | 2023 | 3 | (brak) | 2-s2.0-85195074023 |
| 4487 | Quantifying large language model usage in scientific papers | 2025 | 0 | 10.1038/s41562-025-02273-8 | 2-s2.0-105025664623 |
| 4374 | Quantifying large language model usage in scientific papers | 2025 | 94 | (brak) | 2-s2.0-105012397263 |
| 7509 | ScholarGPT: Fine-Tuning Large Language Models for Discipline-Specific Academic Paper Writing | 2024 | 3 | (brak) | 2-s2.0-105026568528 |
| 7706 | ScholarGPT: Fine-Tuning Large Language Models for Discipline-Specific Academic Paper Writing | 2024 | 0 | (brak) | 2-s2.0-105029216958 |
| 6377 | Technology and Labor Markets: Past, Present, and Future; Evidence from Two Centuries of Innovation | 2025 | 0 | 10.1353/ECA.2025.A995245 | 2-s2.0-105049701163 |
| 5091 | Technology and Labor Markets: Past, Present, and Future; Evidence from Two Centuries of Innovation | 2025 | 0 | 10.1353/ECA.2025.A994512 | 2-s2.0-105047447286 |
| 4220 | THE IMPACT OF AI-BASED FEEDBACK ON METACOGNITIVE SKILLS OF UNIVERSITY STUDENTS: A CROSS-SECTIONAL ANALYSIS | 2026 | 0 | (brak) | 2-s2.0-105043617139 |
| 1830 | THE IMPACT OF AI-BASED FEEDBACK ON METACOGNITIVE SKILLS OF UNIVERSITY STUDENTS: A CROSS-SECTIONAL ANALYSIS | 2026 | 0 | 10.62441/actainnovations.vi.841 | 2-s2.0-105044090685 |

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
| Powtarzający się DOI lub tytuł | Zweryfikować relację; nie sumować cytowań |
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

Poniższy kod pozwala odtworzyć podstawowe liczby, tabelę braków i niezależne scenariusze filtrowania. Plik ZIP należy umieścić w katalogu roboczym albo podać jego pełną ścieżkę. Wymaga Pythona i pandas.

```python
import pandas as pd
from zipfile import ZipFile
from pathlib import Path

archive = Path("export_a93d3fae-2d76-4b6e-b823-4d3815f08d35_2026-12-09T113900.987400583.zip")
with ZipFile(archive) as z:
    csv_name = next(name for name in z.namelist() if name.endswith('.csv'))
    with z.open(csv_name) as f:
        df = pd.read_csv(f, dtype=str, keep_default_na=False)

blank = df.eq('')
cited = pd.to_numeric(df['Cited by'], errors='coerce')
assert cited.notna().all()
assert (cited >= 0).all()
assert df['EID'].is_unique
print('Wymiary:', df.shape)
print('Suma cytowań:', cited.sum())
print('Puste pola:', blank.sum().sum())
print('Zera:', cited.eq(0).sum())
print(pd.DataFrame({'n': blank.sum(), 'pct': blank.mean() * 100})
      .sort_values('n', ascending=False))
print(cited.groupby(df['Year']).agg(
    n='size', suma='sum', srednia='mean', mediana='median',
    zero=lambda s: s.eq(0).sum()))

missing_abstract = df['Abstract'].str.strip().str.lower().isin(
    ['', '[no abstract available]'])
filters = {
    'brak filtra': pd.Series(False, index=df.index),
    'zera': cited.eq(0),
    'brak DOI': blank['DOI'],
    'brak abstraktu': missing_abstract,
    'brak Author Keywords': blank['Author Keywords'],
    'brak Index Keywords': blank['Index Keywords'],
    'brak obu keywords': blank['Author Keywords'] & blank['Index Keywords'],
    'dowolne puste pole': blank.any(axis=1),
}
for name, remove in filters.items():
    keep = ~remove
    print(name, 'pozostałe:', keep.sum(), 'utracone cytowania:',
          cited[remove].sum(), 'średnia:', cited[keep].mean())

q1, q3 = cited.quantile([.25, .75])
threshold = q3 + 1.5 * (q3 - q1)
print('Próg Tukeya:', threshold, 'odstające:', cited.gt(threshold).sum())
print('Top 89:', cited.nlargest(89).sum())

# Potencjalne duplikaty; nie usuwać automatycznie.
doi = df['DOI'].str.strip().str.lower()
title = df['Title'].str.lower()
print(df.loc[doi.ne('') & doi.duplicated(keep=False),
             ['Title', 'Year', 'DOI', 'Cited by', 'EID']])
print(df.loc[title.duplicated(keep=False),
             ['Title', 'Year', 'DOI', 'Cited by', 'EID']])
```

## 13. Pełny wykaz 21 rekordów kluczowych i pliki wynikowe

Poniższy wykaz odpowiada plikowi `scopus_rekordy_kluczowe.csv`. Numery rekordów są pozycjami w źródłowym CSV liczonymi od 1, bez wiersza nagłówka. EID pozwala odszukać publikację niezależnie od kolejności pliku. Jest to celowa selekcja do pogłębionej analizy; inne publikacje również mogą mieć znaczenie.

| Nr | EID | Tytuł | Cytowania | Ocena | Uzasadnienie | Źródło |
| --- | --- | --- | --- | --- | --- | --- |
| 4374 | 2-s2.0-105012397263 | Quantifying large language model usage in scientific papers | 94 | Weryfikacja tożsamości | 94 cytowania, brak DOI, abstraktu, ID autora i afiliacji; identyczny tytuł rekordu z DOI. | [Scopus: 2-s2.0-105012397263](https://www.scopus.com/pages/publications/105012397263?origin=resultslist) |
| 4487 | 2-s2.0-105025664623 | Quantifying large language model usage in scientific papers | 0 | Weryfikacja tożsamości | 0 cytowań; abstrakt badania 1 121 912 prac; identyczny tytuł rekordu z 94 cytowaniami. | [DOI: 10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8) |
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

**Pliki towarzyszące z wcześniejszego audytu:**

- `audyt_scopus_8841.csv` – 8 841 rekordów, 29 kolumn, flagi jakości, anomalie i identyfikatory.
- `scopus_rekordy_kluczowe.csv` – 21 rekordów, 30 kolumn, w tym abstrakty, uzasadnienia i oceny.

Oba pliki: UTF-8 BOM, separator średnikowy. Raport Markdown jest niezależny od plików towarzyszących; odtwarzanie obliczeń wymaga oryginalnego eksportu.

## 14. Ograniczenia i wnioski epistemologiczne

### Ograniczenia

- Statystyki obejmują cały dostarczony eksport, ale nie całą bazę Scopus. Nie jest znana kompletność ani pierwotne zapytanie wyszukiwawcze.
- Ocena merytoryczna opiera się na tytułach i dostępnych abstraktach. Nie przeprowadzono niezależnej weryfikacji u wydawców, oceny pełnych tekstów ani replikacji badań. Linki pochodzą z identyfikatorów w eksporcie; nie potwierdzają samodzielnie aktualności rekordów.
- Cytowania są stanem z eksportu, a nie aktualnym stanem na dzień odczytania raportu. Suma cytowań dotyczy rekordów; może uwzględniać konflikty bibliograficzne. Nie jest liczbą unikatowych dokumentów cytujących.
- Nie można potwierdzić przełomowości prac z zerową cytowalnością; wskazano potencjalne znaczenie i priorytety lektury.
- Nie zbudowano rzeczywistej sieci współcytowań ani mapy dziedzin opartej na klasyfikacji ASJC. Taki etap wymaga dodatkowych danych o relacjach cytowań lub niezależnej klasyfikacji tematycznej. Wymienione obszary naukowe są interpretacją treści, nie formalnym przypisaniem do dyscyplin.
- Progi Tukeya, percentyle, kryteria selekcji i warstwy rekomendowane przyjęto na potrzeby audytu. Nie są uniwersalnymi kryteriami wartości naukowej.

### Wniosek epistemologiczny

Należy rozróżniać anomalię reprezentacji (nietypowy zapis), anomalię obserwacji (odstępstwo od rozkładu) i anomalię poznawczą (potencjalny sygnał ograniczeń dotychczasowego modelu wiedzy). Pierwsza wymaga walidacji, druga kontekstualizacji statystycznej, trzecia pogłębionych badań. Te kategorie mogą współwystępować w jednym rekordzie, ale nie wynikają automatycznie jedna z drugiej.

W tradycyjnym modelowaniu anomalia bywa traktowana jako przeszkoda. W mapowaniu nauki może ujawnić ograniczenie samego modelu, np. premiowanie starych publikacji, niedostrzeganie niszowych dyscyplin albo ignorowanie prac niekompletnie indeksowanych. Dlatego czyszczenie danych jest decyzją metodologiczną, a nie wyłącznie operacją techniczną.

**Nie każda anomalia jest błędem danych. Czasami to właśnie anomalia ujawnia błąd w naszym sposobie rozumienia rzeczywistości.**
