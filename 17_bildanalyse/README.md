# Modul 17 – Bildanalyse & Segmentierung

Bilddaten für die Analyse aufbereiten mit **scikit-image**. Dritter Teil der
Reihe „Daten aufbereiten" nach Textdaten (Modul 13) und numerischen Daten
(Modul 12).

## Konzepte

### Ein Bild ist ein NumPy-Array

Mehr steckt technisch nicht dahinter. Ein Graustufenbild der Größe 700 x 584 ist
ein 2D-Array mit 408 800 Zahlen, jede davon eine Helligkeit. Ein Farbbild hat
eine dritte Dimension für die drei Kanäle R, G und B. Alles Weitere ist normale
Array-Rechnerei.

Wichtig ist der **Wertebereich**, weil daran die meisten Fehler hängen:

| Herkunft | dtype | Bereich |
|---|---|---|
| `io.imread('foto.jpg')` | `uint8` | 0 – 255 |
| `color.rgb2gray(...)` | `float64` | 0.0 – 1.0 |
| `img_as_float(...)` | `float64` | 0.0 – 1.0 |

Schwellenwerte wie `low_threshold=0.1` ergeben nur im 0-bis-1-Bereich Sinn.

### Die Pipeline

| Schritt | Funktion | Zweck |
|---|---|---|
| 1 | `io.imread` + `color.rgb2gray` | laden, 3 Farbkanäle auf 1 Helligkeitskanal reduzieren |
| 2 | `filters.gaussian(sigma=1.0)` | Rauschen glätten |
| 3 | `feature.canny(...)` | Kantenpixel finden |
| 4 | `segmentation.chan_vese(...)` | zusammenhängende Fläche finden |
| 5 | `imshow` + `contour` | Ergebnis prüfen |
| 6 | Kennzahlen berechnen | aus 400 000 Pixeln werden 4 Zahlen |
| 7 | `StandardScaler` | Features für scikit-learn vorbereiten |

### Warum vor Canny glätten?

Der Gauß-Filter ersetzt jeden Pixel durch einen gewichteten Mittelwert seiner
Nachbarn. Einzelne Ausreißer verschwinden. Ohne diesen Schritt reagiert Canny
auf Bildrauschen und liefert hunderte Fragmente statt zusammenhängender
Konturen. `sigma` steuert die Reichweite: zu klein wirkt nicht, zu groß löscht
auch echte Kanten.

### Canny: zwei Schwellen, die zusammenarbeiten

Canny gibt ein **bool-Array** zurück, `True` = Kantenpixel. Die Hysterese:

- über `high_threshold` → sicher Kante
- unter `low_threshold` → sicher keine
- dazwischen → zählt nur, wenn an eine sichere Kante angrenzend

`use_quantiles=True` ist der Parameter, den man leicht überliest: damit sind
0.1 und 0.3 **Quantile der Gradientenstärke**, nicht absolute Werte. 0.3 heißt
dann „die stärksten 70 % der Gradienten". Das macht dieselben Werte über
verschiedene Bilder hinweg brauchbar. Mit `False` müsstest du sie pro Bild
neu suchen.

### Canny vs. Chan-Vese

- **Canny** findet *Linien*: wo ändert sich die Helligkeit stark?
- **Chan-Vese** findet *Flächen*: welcher Bereich gehört zusammen?

Chan-Vese teilt das Bild in zwei Regionen und verschiebt die Grenze iterativ,
bis beide Regionen möglichst einheitlich hell sind.

| Parameter | Bedeutung |
|---|---|
| `mu` | Gewicht auf glatte Kontur. Größer = weniger Zipfel und Löcher |
| `lambda1` / `lambda2` | Gewicht der Abweichung innen bzw. außen |
| `init_level_set` | Startform (`"disk"` = Kreis in der Mitte) |
| `max_num_iter` | Abbruch nach n Schritten, auch ohne Konvergenz |

Weil das Verfahren iterativ ist, hängt das Ergebnis von der Startform ab.

### Feature-Extraktion ist der eigentliche Punkt

```python
features = {
    "edge_density":           edges.mean(),                  # viel Struktur oder glatte Fläche?
    "segment_area":           segmentation.sum(),            # wie groß ist das Objekt?
    "mean_intensity_segment": image[segmentation].mean(),    # wie hell ist es?
    "std_intensity_segment":  image[segmentation].std(),     # wie einheitlich ist es?
}
```

`image[segmentation]` ist **boolesche Maskierung**: weil `segmentation` ein
Array aus `True`/`False` in derselben Form wie `image` ist, liefert der Ausdruck
genau die Helligkeitswerte innerhalb des Segments – als flaches 1D-Array, nicht
als Bild. Darauf lassen sich `.mean()` und `.std()` rechnen.

**Merksatz: Bildanalyse ist Feature-Engineering.** Ein klassisches Modell
rechnet nicht mit Pixeln, sondern mit den Kennzahlen, die du aus dem Bild ziehst.

### Warum skalieren?

`segment_area` liegt im Bereich Hunderttausend, `edge_density` bei 0,1.
Verfahren, die mit Abständen rechnen (k-NN, k-Means, SVM), würden praktisch nur
noch die Fläche sehen. Nach `StandardScaler` haben alle Features dasselbe
Gewicht.

## Dateien

| Datei | Inhalt |
|---|---|
| `bildanalyse_segmentierung.ipynb` | Unterrichts-Pipeline: Laden → Gauß → Canny → Chan-Vese → Visualisierung → Features → StandardScaler |
| `recap_bildanalyse.ipynb` | Eigenes Recap mit `data.coins()` statt `skull.jpg`, jeder Schritt erklärt, mit Selbsttest |

Das Ausgangsbild `skull.jpg` stammt aus dem Unterrichtsmaterial und bleibt lokal
(`.gitignore`). Das Recap läuft ohne es, weil `skimage.data.coins()` in der
Bibliothek mitgeliefert wird.

## Setup

```bash
pip install scikit-image
```

Zieht `imageio`, `tifffile`, `networkx` und `lazy-loader` mit. Getestet mit
scikit-image 0.26.0, scikit-learn 1.9.0, NumPy 2.5.2, Matplotlib 3.11.1.

## Stolpersteine

- **`StandardScaler` liefert `[[0. 0. 0. 0.]]`.** Kein Bug. Der Scaler rechnet
  `(wert - mittelwert) / std` spaltenweise über alle Zeilen. `X.reshape(1, -1)`
  hat nur **eine** Zeile, also ist jeder Wert gleich seinem Spaltenmittelwert
  und der Zähler immer 0. Sinnvoll wird der Schritt erst mit mehreren Bildern:
  eine Zeile pro Bild, eine Spalte pro Feature.
- **Wertebereich prüfen**, bevor du Schwellen setzt. Bei Graustufenbildern ohne
  `rgb2gray` erst `img_as_float()` anwenden.
- **`use_quantiles=True` ändert die Bedeutung** der Canny-Schwellen komplett.
- **`chan_vese` ist iterativ**, das Ergebnis hängt von `init_level_set` ab.
