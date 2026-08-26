# 19 – R für Daten- und Prozessanalyse

Unterricht vom 24.08.2026. Erster Block zu **R** – nach 18 Modulen Python die
zweite Sprache im Werkzeugkasten. Neun Notebooks vom ersten Rechenbefehl bis
zum kompletten Analyseprojekt.

Alle Codebeispiele wurden gegen **R 4.6.1** ausgeführt und laufen fehlerfrei durch.

**Ausführlicher Lernbericht:** [`LERNBERICHT.md`](LERNBERICHT.md) – erklärt alle
neun Notebooks im Detail (38 Seiten als PDF gesetzt). Das gesetzte PDF bleibt
lokal, weil `.gitignore` alle PDFs ausschließt.

---

## Warum überhaupt eine zweite Sprache

Die naheliegende Frage zuerst: Wir können Datenanalyse längst mit Pandas.
Warum dann R?

Die ehrliche Antwort ist nicht „R ist besser". Sie ist **historisch**:

- **Python** wurde als allgemeine Programmiersprache gebaut. Datenanalyse kam
  später dazu – Pandas ist eine Bibliothek, kein Sprachbestandteil.
- **R** wurde 1993 von zwei Statistikern *als Statistiksprache* entworfen.
  Regression, Verteilungen, Tests – das ist hier eingebaut, nicht nachgerüstet.

Das merkt man an Kleinigkeiten. `lm(umsatz ~ alter)` ist in R ein
Sprachkonstrukt mit eigener Formel-Syntax. In Python braucht man dafür
statsmodels oder scikit-learn und deutlich mehr Zeilen.

**Für die DPA-Praxis heißt das:** R ist stark im Statistik-nahen Bereich und in
der Wissenschaft, Python stark überall dort, wo die Analyse Teil eines größeren
Systems ist (Automatisierung, Web, ETL-Strecken, Machine Learning in
Produktion). Wer beides liest, kann in beiden Welten arbeiten. Genau darum geht
es in diesem Modul.

---

## Python ↔ R – die Übersetzungstabelle

Das Wichtigste an diesem Modul: **Du lernst kein neues Denken, nur eine neue
Schreibweise.** Die Konzepte kennst du aus den Modulen 11 bis 15.

### Grundlagen

| Aufgabe | Python | R |
|---|---|---|
| Zuweisung | `x = 5` | `x <- 5` |
| Kommentar | `# ...` | `# ...` |
| Datentyp prüfen | `type(x)` | `class(x)` |
| Umwandeln | `float("15")` | `as.numeric("15")` |
| Liste / Vektor | `[1, 2, 3]` | `c(1, 2, 3)` |
| Länge | `len(x)` | `length(x)` |
| **Erstes Element** | `x[0]` | `x[1]` |
| Fehlender Wert | `None` / `NaN` | `NA` |
| Wahrheitswerte | `True` / `False` | `TRUE` / `FALSE` |

Der Zählbeginn ist der Klassiker: **R zählt ab 1, Python ab 0.** Das erzeugt
bei jedem Umsteiger Off-by-one-Fehler.

### Tabellen – Pandas ↔ dplyr

Siehe [Modul 11 – Pandas](../11_pandas/) und [Modul 13 – Data Cleaning](../13_data-cleaning-textdaten/).

| Aufgabe | Pandas | dplyr |
|---|---|---|
| Struktur ansehen | `df.info()` | `str(df)` |
| Statistik-Überblick | `df.describe()` | `summary(df)` |
| Erste Zeilen | `df.head()` | `head(df)` |
| Größe | `df.shape` | `dim(df)` |
| Spalte auswählen | `df["Umsatz"]` | `df$Umsatz` |
| Mehrere Spalten | `df[["Name", "Umsatz"]]` | `select(df, Name, Umsatz)` |
| Zeilen filtern | `df[df["Umsatz"] > 2000]` | `filter(df, Umsatz > 2000)` |
| Neue Spalte | `df["Jahr"] = df["Umsatz"] * 12` | `mutate(df, Jahr = Umsatz * 12)` |
| Sortieren | `df.sort_values("Umsatz", ascending=False)` | `arrange(df, desc(Umsatz))` |
| Gruppieren | `df.groupby("Abt")["Umsatz"].sum()` | `group_by(Abt) %>% summarise(sum(Umsatz))` |
| Anzahl je Gruppe | `df["Abt"].value_counts()` | `count(df, Abt)` |
| Dubletten weg | `df.drop_duplicates()` | `unique(df)` |
| Fehlende zählen | `df.isna().sum()` | `colSums(is.na(df))` |
| Zeilen mit NA weg | `df.dropna()` | `na.omit(df)` |
| CSV lesen | `pd.read_csv("x.csv")` | `read.csv("x.csv")` |
| CSV schreiben | `df.to_csv("x.csv", index=False)` | `write.csv(df, "x.csv", row.names = FALSE)` |

Die **Pipe** `%>%` ist das Gegenstück zur Method-Chain in Pandas:

```python
# Python
(df[df["Alter"] < 40]
   .groupby("Abteilung")["Umsatz"]
   .sum()
   .sort_values(ascending=False))
```

```r
# R
df %>%
  filter(Alter < 40) %>%
  group_by(Abteilung) %>%
  summarise(Gesamt = sum(Umsatz), .groups = "drop") %>%
  arrange(desc(Gesamt))
```

Gleicher Gedanke, gleiche Reihenfolge. Nur die Klammern wandern.

### Diagramme – Seaborn/Matplotlib ↔ ggplot2

Siehe [Modul 12 – Seaborn](../12_seaborn-visualisierung/) und [Modul 10 – Matplotlib](../10_numpy-matplotlib/).

| Diagramm | Seaborn | ggplot2 |
|---|---|---|
| Streudiagramm | `sns.scatterplot(data=df, x="a", y="b")` | `ggplot(df, aes(a, b)) + geom_point()` |
| Balken (Werte) | `sns.barplot(...)` | `+ geom_col()` |
| Balken (gezählt) | `sns.countplot(...)` | `+ geom_bar()` |
| Histogramm | `sns.histplot(...)` | `+ geom_histogram()` |
| Boxplot | `sns.boxplot(...)` | `+ geom_boxplot()` |
| Linie | `sns.lineplot(...)` | `+ geom_line()` |
| Titel/Achsen | `plt.title()` / `plt.xlabel()` | `+ labs(title=, x=, y=)` |
| Speichern | `plt.savefig("x.png")` | `ggsave("x.png", plot)` |

ggplot2 arbeitet nach der *Grammar of Graphics*: Man addiert Schichten mit `+`.
Seaborn versteckt dieselbe Idee hinter fertigen Funktionen.

### Datenbanken – sqlite3 ↔ DBI

Siehe [Modul 08 – Datenbanken](../08_datenbanken/) und [Modul 18 – ETL](../18_data-warehouse/).

| Aufgabe | Python | R |
|---|---|---|
| Verbinden | `sqlite3.connect("x.db")` | `dbConnect(SQLite(), "x.db")` |
| Abfrage → Tabelle | `pd.read_sql_query(sql, con)` | `dbGetQuery(con, sql)` |
| Tabellen auflisten | `sqlite_master` abfragen | `dbListTables(con)` |
| Tabelle schreiben | `df.to_sql("tab", con)` | `dbWriteTable(con, "tab", df)` |
| Schließen | `con.close()` | `dbDisconnect(con)` |

Das SQL selbst ist **identisch**. Nur die Klammer drumherum wechselt.

---

## Die Notebooks

| Nr | Notebook (Lösung) | Inhalt | Aufgabenblatt | Verwandtes Python-Modul |
|---|---|---|---|---|
| 00 | [Setup & Übersicht](00_Setup_und_Uebersicht_OL.ipynb) | IRkernel, Pakete, Kursplan | – | – |
| 01 | [R-Grundlagen](01_R_Grundlagen_LOESUNG.ipynb) | Variablen, Datentypen, Vektoren | [leer](aufgabenblaetter/01_R_Grundlagen_OL.ipynb) | [01](../01_python-grundlagen/), [02](../02_datentypen/) |
| 02 | [Datenstrukturen & Data Frames](02_Datenstrukturen_DataFrames_LOESUNG.ipynb) | Tabellen, Auswahl, Faktoren | [leer](aufgabenblaetter/02_Datenstrukturen_DataFrames_OL.ipynb) | [11](../11_pandas/) |
| 03 | [Datenimport & Bereinigung](03_Datenimport_und_Bereinigung_LOESUNG.ipynb) | CSV, NA, Dubletten, Ausreißer | [leer](aufgabenblaetter/03_Datenimport_und_Bereinigung_OL.ipynb) | [07](../07_datei-io/), [13](../13_data-cleaning-textdaten/) |
| 04 | [Datenanalyse mit dplyr](04_dplyr_Datenanalyse_LOESUNG.ipynb) | filter, select, mutate, group_by | [leer](aufgabenblaetter/04_dplyr_Datenanalyse_OL.ipynb) | [11](../11_pandas/) |
| 05 | [Visualisierung mit ggplot2](05_ggplot2_Visualisierung_LOESUNG.ipynb) | Streu-, Balken-, Boxdiagramme | [leer](aufgabenblaetter/05_ggplot2_Visualisierung_OL.ipynb) | [10](../10_numpy-matplotlib/), [12](../12_seaborn-visualisierung/) |
| 06 | [Statistik & Regression](06_Statistik_Korrelation_Regression_LOESUNG.ipynb) | Kennzahlen, Korrelation, `lm()` | [leer](aufgabenblaetter/06_Statistik_Korrelation_Regression_OL.ipynb) | [15](../15_mathe-statistik-dpa/) |
| 07 | [SQL und R](07_SQL_und_R_LOESUNG.ipynb) | DBI/RSQLite, SQL vs. dplyr | [leer](aufgabenblaetter/07_SQL_und_R_OL.ipynb) | [08](../08_datenbanken/), [18](../18_data-warehouse/) |
| 08 | [Abschlussprojekt DPA](08_Aufgabe_DPA_LOESUNG.ipynb) | kompletter Analyse-Workflow | [leer](aufgabenblaetter/08_Aufgabe_DPA_OL.ipynb) | [16](../16_projekte/) |
| 09 | [Übung Verkaufsdaten](09_Uebung_Verkaufsdaten.ipynb) | Import, NA, Dubletten, Bericht | – | [13](../13_data-cleaning-textdaten/) |
| 10 | [Übung Diamonds](10_Uebung_Diamonds.ipynb) | dplyr + ggplot2 auf 39.000 Zeilen | – | [11](../11_pandas/), [12](../12_seaborn-visualisierung/) |
| 11 | [Übung E-Commerce](11_Uebung_ECommerce_Analytics.ipynb) | KPIs, `lm()` und `glm()`, Odds Ratios | – | [15](../15_mathe-statistik-dpa/) |

**Aufbau jedes Notebooks:** Kopf mit Ziel und DPA-Fokus → Erklärung mit
lauffähigem Beispiel → Aufgabe 1 (Technik) und Aufgabe 2 (DPA-Praxis) →
Zusammenfassungstabelle mit allen Befehlen des Kapitels.

### Zwei Versionen je Notebook

| Ort | Inhalt |
|---|---|
| Hauptordner, `_LOESUNG` | alle 22 Aufgaben ausgearbeitet, inkl. Interpretationstexten |
| `aufgabenblaetter/`, `_OL` | Schülerversionen mit leeren Lösungszellen – zum selbst Durcharbeiten |

`00_Setup_und_Uebersicht_OL.ipynb` bleibt im Hauptordner: Es enthält keine
Aufgaben, sondern die einmalige Einrichtung, die vor allem anderen kommt.

Die Lösungen verwenden ausschließlich Techniken, die bis zum jeweiligen
Notebook eingeführt wurden (Notebook 02 löst also in Base R, nicht mit dplyr).
Alle acht Lösungs-Notebooks wurden über den IRkernel ausgeführt: 126 Ausgaben,
21 Diagramme, keine Fehler. Die genannten Zahlen sind gegen die tatsächlichen
Ausgaben geprüft.

Die Aufgaben mit Interpretationsteil sind ausformuliert beantwortet – gerade
dort liegt die eigentliche DPA-Leistung, nicht im Code.

---

## Übungsaufgaben vom 21.08.2026

Zwei Aufgabenblätter aus dem Unterricht, beide vollständig gelöst.

**[09 – Verkaufsdaten](09_Uebung_Verkaufsdaten.ipynb)** arbeitet die 13 Schritte
des Aufgabenblatts ab: importieren, prüfen, bereinigen, gruppieren,
visualisieren, Bericht. Datenbasis ist [`verkaufsdaten.csv`](verkaufsdaten.csv),
sechs Zeilen mit zwei absichtlichen Lücken.

**[10 – Diamonds](10_Uebung_Diamonds.ipynb)** filtert und aggregiert den
`diamonds`-Datensatz aus ggplot2 (53.940 Zeilen) und erstellt Streudiagramm
und Boxplot. Erstmals eine Datenmenge, bei der statistische Aussagen tragen.

[`r_grundlagen.R`](r_grundlagen.R) ist das Mitschriftskript aus dem Unterricht,
unverändert übernommen.

**[11 – E-Commerce Analytics](11_Uebung_ECommerce_Analytics.ipynb)** (25.08.2026)
bearbeitet die drei Teile des Aufgabenblatts: KPI-Aggregation je Kundensegment,
zwei Diagramme fürs Management und zwei Regressionsmodelle. Neu gegenüber dem
bisherigen Stoff sind die **logistische Regression** (`glm`, `family = binomial`)
und **Odds Ratios**; `lm()` kennen wir aus Notebook 06.

Die Aufgaben-PDFs bleiben lokal (`.gitignore`).

## Stolpersteine

Gesammelt beim Durchlaufen aller Notebooks. Das sind die Stellen, an denen es
tatsächlich klemmt.

**`NA` frisst jede Berechnung.**
`mean(x)` gibt `NA` zurück, sobald ein einziger Wert fehlt – ohne Warnung, ohne
Fehler. Man braucht `mean(x, na.rm = TRUE)`. Pandas verhält sich hier genau
andersherum und ignoriert `NaN` stillschweigend. **Beide Voreinstellungen sind
gefährlich, nur auf entgegengesetzte Art:** R liefert kein Ergebnis, Pandas
liefert eines auf unbekannt vielen Zeilen.

**Zuweisung mit `<-`, nicht `=`.**
`=` funktioniert zwar, hat aber innerhalb von Funktionsaufrufen eine andere
Bedeutung (Argumentzuweisung). Deshalb ist `<-` Konvention.

**`geom_col()` vs. `geom_bar()`.**
`geom_col()` zeichnet die Werte, die dastehen. `geom_bar()` **zählt** stattdessen
Vorkommen. Wer eine fertige Umsatzspalte hat und `geom_bar()` nimmt, bekommt ein
sinnloses Diagramm ohne Fehlermeldung.

**`summarise()` meldet sich ungefragt.**
Ohne `.groups = "drop"` bleibt das Ergebnis gruppiert und dplyr gibt bei jeder
Ausführung eine Meldung aus. In den Notebooks ist `.groups = "drop"` durchgehend
gesetzt.

**`install.packages()` bricht ohne CRAN-Spiegel ab.**
In einer frischen Umgebung kommt `trying to use CRAN without setting a mirror`.
Notebook 00 setzt deshalb `options(repos = ...)` explizit.

**Verbindungen schließen nicht vergessen.**
`dbDisconnect(con)` gehört ans Ende jeder Datenbankarbeit. In Python erledigt
ein `with`-Block das oft automatisch – in R muss man selbst daran denken.

**Uneinheitliche Texte sind unsichtbare Fehler.**
`"Köln"`, `"koeln "` und `"KÖLN"` sind für R drei verschiedene Kategorien. Eine
Gruppierung liefert dann drei Zeilen statt einer – ohne dass irgendetwas nach
einem Fehler aussieht. Notebook 03 behandelt das mit `trimws()` und `tolower()`.

---

## Was für die Prüfung zählt

Kern für DPA:

- **Der Workflow**, nicht die Syntax: prüfen → bereinigen → analysieren →
  visualisieren → **interpretieren**. Der letzte Schritt ist der, der bewertet wird.
- **`str()` und `summary()`** als Standard-Einstieg in jeden Datensatz.
- **Korrelation ist keine Kausalität.** Bei jedem gefundenen Zusammenhang die
  drei Alternativen prüfen: echte Ursache, umgekehrte Wirkungsrichtung, oder
  eine dritte Größe, die beides beeinflusst.
- **Mittelwert vs. Median:** Bei Umsätzen, Gehältern und Bearbeitungszeiten ist
  der Median meist die ehrlichere Kennzahl, weil er nicht auf Ausreißer reagiert.
- **Stichprobengröße nennen.** Die Beispieldatensätze haben 5 bis 10 Zeilen.
  Jede Aussage darauf ist vorläufig – und das gehört in den Bericht.

---

## Kritischer Hinweis zum Material

Die Beispieldatensätze sind sehr klein (5–10 Zeilen). Das ist didaktisch
sinnvoll, weil man jedes Zwischenergebnis von Hand nachrechnen kann – aber es
erzeugt eine falsche Sicherheit:

- Eine Korrelation über acht Wertepaare ist **statistisch bedeutungslos**,
  auch wenn `cor()` eine schöne Zahl ausgibt.
- Ein Boxplot über sechs Werte zeigt keine belastbare Verteilung.
- Die Regression in Notebook 06 hat mehr Parameter-Unsicherheit als Aussagekraft.

Für den Lerneffekt ist das in Ordnung. In einer echten Auswertung wäre diese
Datenbasis nicht vertretbar – und genau diese Einordnung ist es, was eine
Analystin oder einen Analysten von einem Skript unterscheidet.

---

## Technisches

- Getestet mit **R 4.6.1**
- Pakete: `dplyr`, `ggplot2`, `readr`, `DBI`, `RSQLite`
- Jupyter-Kernel: **IRkernel** (Anzeigename „R")
- Einstieg: Notebook 00 einmal ausführen, danach der Reihe nach

## Quellen

- Unterrichtsmaterial „R für Daten- und Prozessanalyse", Bildungsträger, 24.08.2026
- Ergänzt um eigene Beispiele, Stolpersteine und die Python-Übersetzungstabellen

Original-Aufgabenblätter bleiben aus Urheberrechtsgründen lokal (`.gitignore`).
