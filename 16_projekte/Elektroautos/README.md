# Elektroautos – Datenanalyse-Projekt

Kompletter Durchlauf von zwei rohen CSV-Teilen bis zur Auswertung. Führt die Module 11–14
zusammen: Merge, Cleaning, Speicheroptimierung, Feature Engineering, Visualisierung.

## Szenario
Der Chef hält um 14:00 Uhr eine Pressekonferenz über den Elektroautomarkt und bekommt die
Unterlagen um 13:50 Uhr. Zehn Minuten Lesezeit – die Auswertung muss also auf den Punkt sein.

## Daten
| Datei | Inhalt |
|---|---|
| `ecar_part1.csv` | Brand, Model, AccelSec, TopSpeed_KmH, Range_Km, Efficiency_WhKm |
| `ecar_part2.csv` | FastCharge_KmH, RapidCharge, PowerTrain, PlugType, BodyStyle, Seats, PriceEuro |

103 Fahrzeuge, verbunden über die Spalte `connector`.

**Stolperstellen im Rohmaterial** (bewusst eingebaut):
- `ecar_part2.csv` ist **pipe-separiert** (`sep='|'`), nicht komma-separiert.
- Beide Dateien haben eine namenlose Indexspalte (`Unnamed: 0`).
- `Seats` enthält `?` als Fehlwert-Marker – die Spalte ist deshalb `object`, nicht numerisch.
- `FastCharge_KmH` hat echte `NaN`.
- `Brand` hat ein angehängtes Leerzeichen (`"Tesla "`).

## Spaltenbedeutung
- **AccelSec** – Beschleunigung 0–100 km/h in Sekunden
- **Range_Km** – Reichweite in km
- **Efficiency_WhKm** – Stromverbrauch in Wh pro km
- **FastCharge_KmH** – Reichweite in km nach einer Stunde Schnellladen (theoretischer Wert)
- **RapidCharge** – Schnellladefunktion Yes/No
- **PowerTrain** – FWD / RWD / AWD
- **PriceEuro** – Preis in Euro

## Vorgehen
1. **Data Preprocessing** – Einlesen, Zusammenführen, fehlende Werte, Ausreißer, Speicherplatz, Features
2. **Visualisierung** – Pairplot zur ersten Inspektion, danach gezielte Diagramme zur Fragestellung
