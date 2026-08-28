# 20 – Julia

Unterricht vom 27. und 28.08.2026. Neue Sprache nach Python und R.

Praxisteil: [`uebung_olist.jl`](uebung_olist.jl) – Aufgabenblatt vom 28.08.
mit dem Olist-Kundendatensatz.

---

## Warum Julia

Python ist langsam bei Schleifen, deshalb steckt der schnelle Teil von NumPy
und Pandas in C. Wer etwas Eigenes schnell haben will, muss die Sprache
wechseln. Julia löst genau dieses Problem: Sie wird beim ersten Aufruf
kompiliert und läuft danach in der Größenordnung von C, bleibt aber so
lesbar wie Python.

Der Preis dafür ist die Startzeit. Der erste `using Plots`-Aufruf dauert
spürbar, danach ist alles schnell. Das nennt sich "time to first plot" und
ist die bekannteste Schwäche der Sprache.

## Der Unterschied zu Python und R in einer Tabelle

| Aufgabe | Python (Pandas) | R (dplyr) | Julia (DataFrames.jl) |
|---|---|---|---|
| CSV lesen | `pd.read_csv("d.csv")` | `read.csv("d.csv")` | `CSV.read("d.csv", DataFrame)` |
| Erste Zeilen | `df.head()` | `head(df)` | `first(df, 5)` |
| Zeilen / Spalten | `df.shape` | `dim(df)` | `nrow(df)` / `ncol(df)` |
| Überblick | `df.describe()` | `summary(df)` | `describe(df)` |
| Spalte | `df["Alter"]` | `df$Alter` | `df.Alter` |
| Filtern | `df[df["Alter"] > 30]` | `filter(df, Alter > 30)` | `filter(row -> row.Alter > 30, df)` |
| Sortieren | `df.sort_values("X")` | `arrange(df, X)` | `sort(df, :X)` |
| Gruppieren | `df.groupby("A").mean()` | `group_by(A) %>% summarise()` | `combine(groupby(df, :A), :X => mean)` |
| Balkendiagramm | `sns.barplot(...)` | `+ geom_col()` | `bar(kat, werte)` |
| Speichern | `plt.savefig("p.png")` | `ggsave("p.png")` | `savefig("p.png")` |

Der **Doppelpunkt** vor Spaltennamen (`:customer_state`) ist Julia-typisch.
Das ist ein *Symbol*, kein String – eine Art fester Name, mit dem Julia
schneller arbeiten kann als mit Text.

Der **Punkt** vor Operatoren (`x .+ 1`, `x .^ 2`) heißt *Broadcasting* und
wendet die Operation auf jedes Element an. In R und Pandas passiert das
automatisch, in Julia muss man es hinschreiben.

## Die Aufgabe vom 28.08.

Datensatz: `olist_customers_dataset.csv` aus dem Olist Brazilian E-Commerce
Dataset (Kaggle), 99.441 Zeilen.

| Aufgabe | Inhalt |
|---|---|
| 1 | Daten laden, erste 5 Zeilen, Zeilen- und Spaltenzahl |
| 2 | Eindeutige Kunden je Bundesstaat, Top 10 |
| 3 | Balkendiagramm der Top 10, als `top10_states.png` speichern |
| 4 | Zusatz: Top 5 Städte innerhalb von São Paulo |

### Der entscheidende Punkt der Aufgabe

Es gibt zwei ID-Spalten, und sie bedeuten Verschiedenes:

- `customer_id` – ein Schlüssel **pro Bestellung**, nicht pro Kunde
- `customer_unique_id` – die tatsächliche Kundennummer

Wer nach `customer_id` zählt oder einfach die Zeilen zählt, misst
**Bestellungen** statt Kunden. Für São Paulo macht das 41.746 gegenüber
40.302 aus – rund 1.400 Kunden haben mehrfach bestellt.

Deshalb steht in der Aufgabe ausdrücklich `length(unique(...))`.

### Ergebnis

| Bundesstaat | eindeutige Kunden |
|---|---|
| SP | 40.302 |
| RJ | 12.384 |
| MG | 11.259 |
| RS | 5.277 |
| PR | 4.882 |

São Paulo stellt allein rund 40 % aller Kunden. Innerhalb von SP entfallen
14.984 der 40.302 Kunden auf die Stadt São Paulo selbst.

## Unterrichtsmaterial

Im Ordner [`unterricht/`](unterricht/):

| Datei | Thema |
|---|---|
| `lektion1.jl` | Funktionen, Tupel, Dict, struct |
| `lektion2.jl` | DataFrames, CSV, Chunks, Arrow |
| `lektion3.jl` | SQLite aus Julia |
| `lektion4.jl` | Plots.jl Grundlagen |
| `lektion5.jl` | Eingabe über `readline()`, `tryparse` |
| `lektion6.jl` | Diagrammtypen, Teildiagramme |
| `lektion7.jl` | CairoMakie, 3D |
| `lektion8.jl` | MLJ, Decision Tree auf Iris |
| `lektion9.jl` / `lektion11.jl` | Flux, neuronale Netze |
| `lektion10.jl` | CUDA |
| `Cheatsheet_Julia_1–5.md` | Begleitmaterial |

Die Lektionen 2, 4 und 5 wurden am 28.08. erweitert – hier liegt jeweils die
neuere Fassung.

## Setup

```
julia
] add CSV DataFrames Plots
```

Skript ausführen:

```
cd 20_julia
julia uebung_olist.jl
```

Getestet mit **Julia 1.12.7**.

## Hinweise

Der Datensatz `olist_customers_dataset.csv` (8,6 MB) liegt nicht im Repo,
passend zur Regel für große Datensätze. Er stammt aus dem
[Olist Brazilian E-Commerce Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
auf Kaggle und muss neben dem Skript liegen.

Die erzeugten PNG-Dateien sind ebenfalls ausgeschlossen, sie entstehen beim
Ausführen neu.
