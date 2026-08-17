# Modul 12 – Seaborn & Visualisierung

Statistische Diagramme mit wenig Code – aufbauend auf Matplotlib.

## Konzepte

### Warum überhaupt visualisieren?
Das Auge erfasst Muster schneller als Zahlenkolonnen. Beziehungen zwischen Spalten werden
sichtbar, die in einer Tabelle untergehen. Vor jedem Plot steht die Frage:
**Was will ich zeigen?** Danach richten sich Diagrammtyp, Farben und Gruppierung.
Sind Farbverläufe oder Legenden unlesbar, sind die Daten zu fein gruppiert – dann eine
Ebene höher gehen (Länder → Kontinente).

### Die Bibliotheks-Landkarte
- **Matplotlib** – Basis, auf die alle anderen aufsetzen. Zwei Arbeitsweisen:
  *Axes-Methode* (objektorientiert: erst Figure als Container, dann Axes darauf, Plots auf die Axes)
  und *pyplot* (Matlab-Stil, kürzer, weniger Kontrolle).
- **Seaborn** – kurze Syntax, statistische Plots, ideal für den ersten Blick in die Daten.
- **Plotly / Plotly Express** – interaktive Grafiken, mit *Dash* als Webseite ohne HTML-Kenntnisse.
- **Bokeh** – ebenfalls interaktive Plots.

### Scatterplot vs. Lineplot
- `sns.scatterplot()` zeichnet **jede Zeile als eigenen Punkt**, aggregiert nie.
  Zeigt Verteilung und Streuung.
- `sns.lineplot()` kann pro X-Wert nur einen Punkt zeichnen. Liegen dort mehrere Y-Werte,
  bildet Seaborn automatisch den **Mittelwert** und legt ein **95-%-Konfidenzintervall**
  als Schatten darum. Breiter Schatten = starke Streuung dahinter.
  `errorbar=None` schaltet ihn ab.
- **`hue` hebt die Aggregation auf**: aus einer gemittelten Linie werden viele einzelne.

### Zusatzinformation in den Plot bringen
| Parameter | sichtbar über | Customizing | Reihenfolge | Normierung |
|---|---|---|---|---|
| `hue` | Farbe | `palette` | `hue_order` | `hue_norm` |
| `size` | Punktgröße | `sizes` | `size_order` | `size_norm` |
| `style` | Symbol/Marker | `markers` | `style_order` | – |

`hue` erwartet kategorische Daten; numerische Spalten vorher mit `pd.cut()` in Klassen teilen.
Titel gibt es nur über Matplotlib (`plt.title()` bzw. `.set_title()`), die Seaborn-Funktionen
haben keinen `title`-Parameter. Mehrere Plots nebeneinander über `plt.subplots()` und `ax=`.

### Weitere Plots
`boxplot` (Verteilung je Kategorie), `pairplot` (alle Spaltenpaare auf einmal),
`heatmap` (Matrix, z. B. Korrelationen mit `annot=True`).

## Dateien

| Datei | Inhalt |
|---|---|
| `Einfuehrung_in_die_Visualisierung.ipynb` | Warum visualisieren, worauf achten, Bibliotheks-Landkarte, `flights`-Heatmap |
| `Basic Charts - Scatterplot (seaborn)-20260813.ipynb` | Scatterplot-Parameter Schritt für Schritt am `tips`-Datensatz |
| `seaborn_py/Basic Charts - Scatterplot (seaborn)-ZSC.ipynb` | ältere Fassung derselben Einheit, mit Titanic-Beispiel |
| `Numerische_Daten_visualisieren.ipynb` | Buchkapitel 6.3.3 (S. 342–358): Matplotlib-Scatter auf Iris und Mietdaten, Pandas-Grundlagen, `boxplot`/`pairplot`/`heatmap` |
| `flights_recap.ipynb` | Eigenes Recap: Scatter → Line → Line mit `hue`, Konfidenzintervall erklärt |
| `seaborn_py/seab_1.ipynb` | Sammlung weiterer Plot-Typen |

## Übungen

Scatterplot-Grundlagen, Datenanalyse-Aufgaben mit Seaborn,
`flights`-Datensatz: Scatterplot mit `hue='month'`, Lineplot mit Konfidenzintervall,
Lineplot mit einer Linie je Monat (Saisonalität).

## Hinweise

- `sns.load_dataset(...)` lädt beim ersten Aufruf aus dem Internet nach `~/seaborn-data`.
- `Numerische_Daten_visualisieren.ipynb` liest `iris.csv`, `iris-pandas.csv` und
  `size-rent.csv`. Diese Dateien lagen dem Unterrichtsmaterial nicht bei. Für die
  Iris-Teile ist `sns.load_dataset('iris')` der Ersatz (Spalten dort `sepal_length` statt
  `SepalLength`).
- Im selben Notebook läuft `iris.corr()` unter pandas 3 auf einen Fehler, weil die
  Klassifikationsspalte Text enthält. Richtig: `iris.corr(numeric_only=True)`.
