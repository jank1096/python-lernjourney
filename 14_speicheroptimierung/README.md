# Modul 14 – Speicheroptimierung mit Pandas

Wie man den RAM-Verbrauch eines DataFrames drastisch senkt, ohne Informationen zu verlieren.
Kern des Themas: Pandas wählt beim Einlesen sichere, aber oft zu große Datentypen. Mit den richtigen Typen lässt sich der Speicherbedarf typisch um **75–85 %** reduzieren.

## Das Grundproblem

Ein DataFrame liegt komplett im Arbeitsspeicher (RAM). Wie viel Platz ein Wert braucht, hängt vom Datentyp ab:

- `int64` = 8 Bytes pro Zahl
- `int8` = 1 Byte pro Zahl (achtmal kleiner)
- Text als `object` = besonders teuer, jeder String wird einzeln gespeichert

Pandas nimmt beim Import automatisch verschwenderische Typen: kleine Ganzzahlen landen als `int64`, Text als `object`. Bei wenigen Zeilen egal, bei Millionen Zeilen sprengt es den RAM.

## Schritt 1: Diagnose

```python
df.info()                        # Überblick: Spalten, dtype, Nicht-NaN-Anzahl
df.dtypes                        # nur die Datentypen
df['spalte'].unique().size       # Anzahl verschiedener Werte (Kardinalität)
df.memory_usage(deep=True)       # echter Speicher pro Spalte (Bytes)
df.memory_usage(deep=True).sum() # Gesamtspeicher
```

**`deep=True` ist entscheidend.** Ohne `deep` zählt Pandas bei Text-Spalten nur den Zeiger (8 Bytes pro Zelle), nicht den echten String dahinter. Der Vergleich zeigt, wie viel die `object`-Spalten verstecken:

```python
verhaeltnis = df.memory_usage(deep=True).sum() / df.memory_usage().sum()
```

## Schritt 2: Auf einer Kopie arbeiten

```python
df_opti = df.copy()   # Original bleibt unangetastet -> ehrlicher Vorher/Nachher-Vergleich
```

## Schritt 3: Hebel 1 – `category` für sich wiederholenden Text

Eine `object`-Spalte speichert jeden String einzeln. `category` legt jeden **einzigartigen** Wert nur **einmal** in eine Lookup-Tabelle; die Spalte hält dann nur noch kleine Ganzzahl-Codes, die dorthin zeigen.

```python
df_opti['sex']    = df_opti['sex'].astype('category')
df_opti['pclass'] = df_opti['pclass'].astype('category')
```

**Wann sinnvoll:** wenige verschiedene Werte im Verhältnis zu den Zeilen (niedrige Kardinalität), z. B. `sex`, `pclass`, `embarked`.
**Nicht sinnvoll:** bei fast durchgehend verschiedenen Werten (z. B. `age`, `fare`) oder wenn man mit der Spalte rechnen will.

## Schritt 4: Hebel 2 – Downcasting für Zahlen

Kleine Zahlen brauchen keine 8 Bytes. Man wählt den kleinsten Typ, in den der Wertebereich noch passt.

| Typ | Bereich | Bytes |
|-----|---------|-------|
| `int8` | -128 … 127 | 1 |
| `uint8` | 0 … 255 | 1 |
| `int16` | -32.768 … 32.767 | 2 |
| `uint16` | 0 … 65.535 | 2 |
| `int32` | ± 2,1 Mrd | 4 |
| `int64` | ± 9 Trillionen | 8 |
| `float16 / 32 / 64` | Kommazahlen, wachsende Genauigkeit | 2 / 4 / 8 |

**Overflow-Falle:** Passt eine Zahl nicht in den Typ, kippt sie um (Wraparound) und wird falsch. Also erst den Maximalwert prüfen, dann den Typ wählen.

```python
# nur positive Zahlen -> unsigned (uint8)
df_opti[["sibsp","parch"]] = df_opti[["sibsp","parch"]].apply(pd.to_numeric, downcast="unsigned")

# Kommazahlen -> float32 statt float64
df_opti[["fare"]] = df_opti[["fare"]].apply(pd.to_numeric, downcast="float")
```

- `downcast="unsigned"` nur wenn nie negativ
- `downcast="integer"` wenn auch negativ möglich
- `downcast="float"` für Kommazahlen (float64 -> float32)

## Schritt 5: Datenbereinigung zuerst

Ein einziges `NaN` zwingt eine ganze Ganzzahl-Spalte auf `float`, weil klassisches `int` kein `NaN` halten kann. Erst die fehlenden Werte bereinigen, dann geht Integer:

```python
df_opti["alter"] = round(df_opti["alter"]).astype("Int8")  # großes "Int8" = nullable, hält NaN
```

Merke: `int8` (klein, NumPy) kann kein `NaN`, `Int8` (groß, Pandas) schon.

## Schritt 6: Ergebnis messen

```python
reduktion = (df.memory_usage(deep=True).sum() - df_opti.memory_usage(deep=True).sum()) \
            / df.memory_usage(deep=True).sum()
print(f"Reduktion um: {reduktion*100:.2f}%")
```

## Sonderfall: schon beim Einlesen optimieren

Bei sehr großen CSVs ist das nachträgliche Optimieren zu spät, weil beim Laden kurz eine Speicher-Spitze entsteht. Deshalb direkt beim `read_csv` eingreifen:

```python
# a) nur nötige Spalten laden
pd.read_csv("datei.csv", usecols=["pickup","fare"])

# b) Typen sofort festlegen
pd.read_csv("datei.csv", dtype={"passengers": "int8"}, parse_dates=["pickup"])

# c) Chunking, wenn die Datei größer als der RAM ist
summe = 0
for chunk in pd.read_csv("datei.csv", chunksize=1000):
    summe += chunk["fare"].sum()
```

`gr_ds.py` in diesem Modul zeigt die Mini-Variante: `nrows=100` lädt nur die ersten Zeilen zur Voranalyse.

## Roter Faden

1. Diagnose (`info`, `dtypes`, `memory_usage(deep=True)`, Kardinalität)
2. Kopie anlegen
3. Text mit wenig verschiedenen Werten -> `category`
4. Zahlen -> Downcasting (unsigned / integer / float32)
5. `NaN` bedenken (bereinigen, dann Integer oder `Int8`)
6. Reduktion in Prozent messen
7. Bei Riesen-CSV schon beim `read_csv` mit `usecols` + `dtype` + `chunksize`

## Dateien in diesem Modul

| Datei | Inhalt |
|-------|--------|
| `speicheroptimierung.ipynb` | Notebook: Diagnose, `category`, Downcasting am Titanic-Datensatz |
| `recap_speicheroptimierung.ipynb` | Recap mit Messwerten: Diamanten nachträglich schrumpfen (10,98 → 1,49 MB, −86 %) und Taxis über `usecols`/`dtype`/`chunksize` gar nicht erst voll laden (−95 %) |
| `gr_ds.py` | Einlesen großer CSV mit `nrows` (Voranalyse) |
| `grosses_dataset.csv` | Test-Datensatz (lokal, nicht im Git) |

Aufgabenstellungen (lokal): `aufgabe_datenoptimierung.pdf`, `aufgabe_diamanten.pdf`.
