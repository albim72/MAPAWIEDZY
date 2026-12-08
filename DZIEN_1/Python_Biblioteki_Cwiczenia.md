# Python i biblioteki – laboratoria ogólne

Dodatkowy materiał dla początkujących. Wszystkie dane są syntetyczne. Nie wymaga Scopusa.


## Jak używać

Otwórz notebook w lokalnym Jupyter lub Google Colab. W ChatGPT możesz wkleić prompt z każdego LAB i poprosić o wykonanie kodu. Notebook uczestnika zawiera demonstracje i miejsce na zadanie; notebook trenera ma rozwiązania oraz wyniki. Nie potrzeba wykonywać wszystkich laboratoriów dziś: wybierz 01–04 (65 min) lub 01, 03, 08 (55 min).


## LAB 01 | Python od zera (15 min)

Zmienna, typ, lista, słownik, warunek, pętla i funkcja.

### Zmienne i typy

Python przechowuje wartości w zmiennych. Funkcja type pozwala sprawdzić rodzaj danych.

```python
liczba = 120
nazwa = "Biblioteka"
srednia = 4.5
aktywny = True
for x in [liczba, nazwa, srednia, aktywny]:
    print(x, type(x).__name__)
```

### Listy, słowniki, warunki

Lista przechowuje wiele elementów; słownik przypisuje wartości do kluczy. Pętla przechodzi przez elementy.

```python
oceny = [3, 5, 4, 2, 5]
student = {"imie": "Anna", "oceny": oceny}
for ocena in student["oceny"]:
    print(ocena, "zaliczone" if ocena >= 3 else "niezaliczone")
```

### Funkcje

Funkcja to wielokrotnie używany fragment kodu z argumentami i wynikiem.

```python
def srednia_ocen(wartosci):
    return sum(wartosci) / len(wartosci) if wartosci else None
print(srednia_ocen(oceny))
```

### Zadanie

Oblicz średnią i liczbę ocen zaliczonych dla [2, 3, 4, 5, 5]. Napisz funkcję zwracającą odsetek zaliczonych.

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: Python od zera. Zmienna, typ, lista, słownik, warunek, pętla i funkcja. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Oblicz średnią i liczbę ocen zaliczonych dla [2, 3, 4, 5, 5]. Napisz funkcję zwracającą odsetek zaliczonych.

---

## LAB 02 | NumPy – wektory i macierze (15 min)

Operacje na tablicach bez ręcznych pętli.

### Wektory

Tablica NumPy jest strukturą do obliczeń liczbowych. Operacje działają element po elemencie.

```python
import numpy as np
x = np.array([10, 20, 30, 40])
print(x * 2, x.mean(), x.std())
print(x[x > 20])
```

### Macierze

Wiersze reprezentują osoby, kolumny trzy umiejętności. Transpozycja zmienia wiersze z kolumnami.

```python
M = np.array([[1,0,1],[1,1,0],[0,1,1],[1,1,1]])
print(M.shape)
print(M.sum(axis=0))
print(M.T @ M)
```

### Zadanie

Dodaj osobę [1,0,0]. Oblicz nową macierz współwystępowania i liczbę osób z każdą umiejętnością.

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: NumPy – wektory i macierze. Operacje na tablicach bez ręcznych pętli. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Dodaj osobę [1,0,0]. Oblicz nową macierz współwystępowania i liczbę osób z każdą umiejętnością.

---

## LAB 03 | Pandas – analiza danych (20 min)

DataFrame, filtrowanie, agregacja, braki, duplikaty.

### Tworzenie i zapis CSV

DataFrame przypomina tabelę z nazwanymi kolumnami. Dane demonstracyjne są syntetyczne.

```python
import pandas as pd
from io import StringIO
raw = """id,dzial,kwota
1,A,100
2,B,200
3,A,150
4,B,
5,A,300
3,A,150
"""
df = pd.read_csv(StringIO(raw))
print(df.to_string(index=False))
print(df.isna().sum())
print("Duplikaty:", df.duplicated().sum())
```

### Czyszczenie

Najpierw usuwamy dokładne duplikaty. Brak kwoty oznaczamy jako brak, nie zero. Mediana to tylko demonstracyjna imputacja.

```python
clean = df.drop_duplicates().copy()
clean["kwota"] = clean["kwota"].fillna(clean["kwota"].median())
print(clean)
print(clean.groupby("dzial")["kwota"].agg(["count","sum","mean"]))
```

### Zadanie

Wybierz rekordy o kwocie >= 150. Oblicz ich liczbę i sumę, zapisz do CSV wyniki_pandas.csv.

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: Pandas – analiza danych. DataFrame, filtrowanie, agregacja, braki, duplikaty. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Wybierz rekordy o kwocie >= 150. Oblicz ich liczbę i sumę, zapisz do CSV wyniki_pandas.csv.

---

## LAB 04 | Matplotlib – wizualizacja (15 min)

Dobór wykresu do pytania, osie i jednostki.

### Wykres słupkowy

Służy do porównywania kategorii. Zawsze nazywaj osie i podawaj jednostki.

```python
import matplotlib.pyplot as plt
miesiace = ["I","II","III","IV","V"]
liczby = [45, 70, 55, 90, 110]
plt.bar(miesiace, liczby)
plt.xlabel("Miesiąc"); plt.ylabel("Liczba wizyt")
plt.title("Wizyty w bibliotece – dane syntetyczne")
plt.show()
```

### Wykres liniowy

Linia pokazuje zmiany uporządkowane w czasie, nie dowodzi ich przyczyny.

```python
plt.plot(miesiace, liczby, marker="o")
plt.xlabel("Miesiąc"); plt.ylabel("Liczba wizyt")
plt.title("Zmiana liczby wizyt")
plt.grid(alpha=0.3); plt.show()
```

### Zadanie

Zbuduj wykres punktowy dla godzin nauki [1,2,3,4,5] i punktów [35,50,48,70,80]. Opisz, czego wykres nie dowodzi.

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: Matplotlib – wizualizacja. Dobór wykresu do pytania, osie i jednostki. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Zbuduj wykres punktowy dla godzin nauki [1,2,3,4,5] i punktów [35,50,48,70,80]. Opisz, czego wykres nie dowodzi.

---

## LAB 05 | SciPy – statystyka (15 min)

Średnia, mediana, korelacja i wartość odstająca.

### Statystyki opisowe

Porównujemy średnią z medianą w obecności ekstremalnej obserwacji.

```python
import numpy as np
from scipy import stats
czasy = np.array([10,12,11,13,12,80])
print("Średnia:", np.mean(czasy), "Mediana:", np.median(czasy))
print("Odchylenie standardowe próby:", np.std(czasy, ddof=1))
```

### Korelacja

Pearson mierzy zależność liniową; Spearman zależność monotoniczną. Żaden nie dowodzi przyczynowości.

```python
x = [1,2,3,4,5,6]
y = [2,4,5,8,9,11]
print(stats.pearsonr(x,y))
print(stats.spearmanr(x,y))
```

### Zadanie

Porównaj średnią i medianę po usunięciu 80. Czy usunięcie obserwacji jest automatycznie uzasadnione?

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: SciPy – statystyka. Średnia, mediana, korelacja i wartość odstająca. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Porównaj średnią i medianę po usunięciu 80. Czy usunięcie obserwacji jest automatycznie uzasadnione?

---

## LAB 06 | Scikit-learn – regresja (20 min)

Uczenie modelu, predykcja, wydzielony zbiór testowy.

### Dane i podział

Dane syntetyczne. Zbiór testowy odkładamy przed uczeniem, aby ocenić model na niewidzianych przykładach.

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
rng = np.random.default_rng(42)
X = np.arange(1,101).reshape(-1,1)
y = 15 + 2.5 * X[:,0] + rng.normal(0,5,len(X))
Xtr,Xte,ytr,yte = train_test_split(X,y,test_size=.25,random_state=42)
```

### Uczenie i ocena

Model dopasowuje zależność liniową. MAE opisuje przeciętny bezwzględny błąd na teście.

```python
model = LinearRegression().fit(Xtr,ytr)
pred = model.predict(Xte)
print("Współczynnik:", model.coef_[0])
print("MAE:", mean_absolute_error(yte,pred))
print("Prognoza dla 50:", model.predict([[50]])[0])
```

### Zadanie

Porównaj MAE regresji z prostym modelem przewidującym średnią zbioru uczącego. Dlaczego nie oceniamy na danych uczących?

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: Scikit-learn – regresja. Uczenie modelu, predykcja, wydzielony zbiór testowy. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Porównaj MAE regresji z prostym modelem przewidującym średnią zbioru uczącego. Dlaczego nie oceniamy na danych uczących?

---

## LAB 07 | Scikit-learn – klasteryzacja (20 min)

Uczenie bez etykiet: K-means i wpływ liczby klastrów.

### Generowanie punktów

Tworzymy trzy syntetyczne skupiska punktów. Algorytm nie otrzyma etykiet.

```python
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt
X, _ = make_blobs(n_samples=150,centers=[(-3,-3),(0,4),(4,-1)],cluster_std=.7,random_state=42)
plt.scatter(X[:,0],X[:,1]); plt.title("Dane bez etykiet"); plt.show()
```

### K-means

Model minimalizuje sumę kwadratów odległości od centroidów. Liczbę grup wybiera badacz.

```python
km = KMeans(n_clusters=3,random_state=42,n_init=10)
labels = km.fit_predict(X)
plt.scatter(X[:,0],X[:,1],c=labels,cmap="viridis")
plt.scatter(*km.cluster_centers_.T,marker="X",s=130)
plt.title("K-means: k=3"); plt.show()
print("Silhouette:", silhouette_score(X,labels))
```

### Zadanie

Porównaj k=2,3,4,5 według silhouette. Czy kolor klastra ma znaczenie semantyczne sam w sobie?

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: Scikit-learn – klasteryzacja. Uczenie bez etykiet: K-means i wpływ liczby klastrów. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Porównaj k=2,3,4,5 według silhouette. Czy kolor klastra ma znaczenie semantyczne sam w sobie?

---

## LAB 08 | NetworkX – sieci i grafy (20 min)

Węzły, krawędzie, stopień, pośrednictwo, społeczności.

### Budowa sieci

Przykład syntetycznej współpracy dwóch zespołów z jednym połączeniem między nimi.

```python
import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
G.add_edges_from([("A","B"),("B","C"),("A","C"),("D","E"),("E","F"),("D","F"),("C","D")])
print("Węzły:",G.number_of_nodes(),"Krawędzie:",G.number_of_edges())
nx.draw(G, nx.spring_layout(G,seed=42),with_labels=True,node_size=800)
plt.show()
```

### Centralność

Stopień mówi o liczbie sąsiadów. Betweenness mierzy udział w najkrótszych ścieżkach między innymi węzłami.

```python
print("Stopień:",dict(G.degree()))
print("Pośrednictwo:",nx.betweenness_centrality(G))
print("Społeczności:",list(nx.community.greedy_modularity_communities(G)))
```

### Zadanie

Usuń krawędź C–D i sprawdź liczbę spójnych składowych. Co to oznacza w kontekście sieci współpracy?

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: NetworkX – sieci i grafy. Węzły, krawędzie, stopień, pośrednictwo, społeczności. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Usuń krawędź C–D i sprawdź liczbę spójnych składowych. Co to oznacza w kontekście sieci współpracy?

---

## LAB 09 | JSON i API – skąd biorą się dane (15 min)

Struktura JSON, zagnieżdżone pola, odczyt danych z odpowiedzi API.

### JSON bez internetu

Symulowana odpowiedź API; to nie są wyniki prawdziwego zapytania. W rzeczywistej integracji odpowiedź HTTP ma podobną strukturę.

```python
import json
import pandas as pd
payload = '{"results":[{"id":"P1","title":"Study A","year":2024},{"id":"P2","title":"Study B","year":2025}]}'
obj = json.loads(payload)
print(obj["results"][0]["title"])
df = pd.DataFrame(obj["results"])
print(df)
```

### Walidacja

Sprawdzamy, czy istnieje oczekiwany klucz i czy dane mają prawidłowy typ.

```python
assert isinstance(obj.get("results"),list)
print(df.dtypes)
print(df.groupby("year").size())
```

### Zadanie

Dodaj trzeci rekord P3 z rokiem 2025, przelicz liczbę rekordów na rok.

### Prompt do ChatGPT

Jestem początkującym użytkownikiem Pythona. Naucz mnie: JSON i API – skąd biorą się dane. Struktura JSON, zagnieżdżone pola, odczyt danych z odpowiedzi API. Użyj prostych danych syntetycznych. Wykonaj rzeczywisty kod Python, pokaż kod, wynik i wyjaśnij każdą linię. Następnie pomóż mi wykonać zadanie: Dodaj trzeci rekord P3 z rokiem 2025, przelicz liczbę rekordów na rok.

---