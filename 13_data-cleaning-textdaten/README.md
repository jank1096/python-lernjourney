# Modul 13 – Data Cleaning & Textdaten

Rohdaten in analysefähige Form bringen und Text für Machine Learning aufbereiten.

## Konzepte
- **Data Cleaning**: fehlende Werte (`NaN`), Duplikate, String-Bereinigung, Typkorrektur.
- **Joins/Merge**: Tabellen über Schlüssel verbinden; **Anti-Join** über `indicator` findet, was nur in einer Tabelle steht.
- **Textaufbereitung**: Normalisierung (Kleinschreibung, Sonderzeichen weg), zeichenweise Codierung mit eigenem Mapping, Zeichenstatistik.
- **Vektorisierung**: **Bag-of-Words** (`CountVectorizer`), **Stoppwörter** entfernen, `min_df`/`max_df`.
- **N-Gramme**: `ngram_range` erhält Wortfolgen – rettet Verneinungen wie „nicht gut", die BoW sonst verliert.
- **Hashing**: `HashingVectorizer` bildet Wörter ohne Vokabular auf eine feste Spaltenzahl ab – konstanter Speicher, dafür keine Rückabbildung auf Wörter.

## Dateien
| Datei | Inhalt |
|---|---|
| `recap_textvorverarbeitung.ipynb` | Eigenes Recap: Normalisieren → BoW → Bigramme → Hashing, jeweils mit Begründung und den typischen Fallen |
| `Daten_aufbereiten_RW.ipynb` | Unterricht: `CharArray`, BoW, n-Gramme, Hashing (Buchbegleitung Kap. 6.3) |
| `BoW.ipynb` | `CountVectorizer` Grundlagen + Darstellung als DataFrame |
| `Textdaten_aufbereiten_Weiterbildung.ipynb` | Normalisierung und Stoppwörter kompakt |
| `Pruefung_Textdaten_aufbereiten.ipynb` | Prüfungsformat mit TODO-Zellen |
| `Join mit Pandas.ipynb`, `daten_bereinigen.ipynb` | Merge/Anti-Join und Cleaning auf Titanic |

## Übungen
Join mit Pandas (Titanic), Textdaten aufbereiten + Prüfung, Data-Cleaning- und Netflix-Challenge,
Bag-of-Words per Hand (Korpus aus 3 Kundenbewertungen, Vokabular und Matrix ohne Code aufstellen).
