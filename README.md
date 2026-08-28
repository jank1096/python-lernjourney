# Python Lernjourney – Fachinformatiker Daten- & Prozessanalyse

Dokumentierter Lernweg meiner Umschulung zum Fachinformatiker (Fachrichtung Daten- und Prozessanalyse).
Von den ersten Python-Grundlagen bis zu Datenanalyse, Datenbanken und Speicheroptimierung mit Pandas –
seit Modul 19 ergänzt um **R** als zweite Analysesprache.

Jedes Modul enthält eine eigene README mit **Konzept einfach erklärt**, dem **Code** und der **Aufgabenstellung**.
Ziel: Wer sich das Repo anschaut, versteht die Themen direkt und sieht den roten Faden.

## Lernpfad

| # | Modul | Inhalt |
|---|-------|--------|
| 01 | [Python-Grundlagen](01_python-grundlagen/) | Variablen, Operatoren, Ein-/Ausgabe, erste Programme |
| 02 | [Datentypen](02_datentypen/) | Listen, Tuples, Dictionaries, Sets, Strings |
| 03 | [Strings, Regex & datetime](03_strings-regex-datetime/) | String-Verarbeitung, reguläre Ausdrücke, Datum/Zeit |
| 04 | [Funktionen & Rekursion](04_funktionen-rekursion/) | Funktionen, Rekursion, Lambda, args/kwargs, match-case |
| 05 | [Fehlerbehandlung](05_fehlerbehandlung/) | Exceptions, try/except, eigene Fehlerklassen |
| 06 | [Objektorientierung (OOP)](06_oop/) | Klassen, Vererbung, Decorators, abstrakte Klassen, Packages |
| 07 | [Datei-IO](07_datei-io/) | CSV, JSON, XML, Dateien lesen und schreiben |
| 08 | [Datenbanken](08_datenbanken/) | SQLite, MySQL, SQL, Pandas mit Datenbanken |
| 09 | [GUI-Entwicklung](09_gui/) | tkinter, PyQt, CustomTkinter, MVC-Struktur |
| 10 | [NumPy & Matplotlib](10_numpy-matplotlib/) | Arrays, Vektorrechnung, Diagramme |
| 11 | [Pandas](11_pandas/) | DataFrames, groupby, pivot, cut, Category, Data-IO |
| 12 | [Seaborn & Visualisierung](12_seaborn-visualisierung/) | statistische Diagramme, Analyse-Challenges |
| 13 | [Data Cleaning & Textdaten](13_data-cleaning-textdaten/) | Bereinigung, Regex/Bag-of-Words, Joins |
| 14 | [Speicheroptimierung](14_speicheroptimierung/) | Datentypen und RAM-Verbrauch mit Pandas senken |
| 15 | [Mathe & Statistik (DPA)](15_mathe-statistik-dpa/) | Logik, Mengen, Vektoren, Wahrscheinlichkeit, Stochastik |
| 16 | [Projekte](16_projekte/) | Bibliothek, Garage, Login-App, IoT/MQTT, E-Commerce-Pipeline |
| 17 | [Bildanalyse & Segmentierung](17_bildanalyse/) | scikit-image: Canny, Chan-Vese, Feature-Extraktion für ML |
| 18 | [Data Warehouse & ETL](18_data-warehouse/) | OLTP/OLAP, Data Lake/Mart, Schema on read/write, ETL-Praxis mit SQLite + Pandas |
| 19 | [R für Datenanalyse](19_r-datenanalyse/) | R-Grundlagen, dplyr, ggplot2, Regression, DBI – mit Python↔R-Übersetzungstabellen |
| 20 | [Julia](20_julia/) | DataFrames.jl, CSV.jl, Plots.jl – Olist-Kundenanalyse |

## Aufbau eines Moduls

```
NN_thema/
├─ README.md      Konzept einfach erklärt + was ich gelernt habe
├─ *.py / *.ipynb Mein Code und Lösungen
└─ (Aufgaben-PDFs bleiben lokal, siehe Hinweis unten)
```

## Hinweise

- **Fremde Lösungen sind anonymisiert.** Übungen wurden in der Klasse gemeinsam bearbeitet; Namen von Mitlernenden wurden entfernt.
- **Aufgaben-PDFs** stammen vom Bildungsträger und sind aus urheberrechtlichen Gründen nicht öffentlich (`.gitignore`). Die Konzepte werden in den Modul-READMEs mit eigenen Worten erklärt.
- Große Datensätze (z. B. `grosses_dataset.csv`) sind ebenfalls ausgeschlossen.

## Tech-Stack

Python · Pandas · NumPy · Matplotlib · Seaborn · scikit-image · scikit-learn · SQLite/MySQL · tkinter/PyQt · Jupyter

**R** · dplyr · ggplot2 · DBI/RSQLite · IRkernel

**Julia** · DataFrames.jl · CSV.jl · Plots.jl
