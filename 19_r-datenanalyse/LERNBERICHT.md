---
title: "R für Daten- und Prozessanalyse"
subtitle: "Lernbericht zum Unterrichtsblock vom 24.08.2026 -- Modul 19 der Python-Lernjourney"
author: "Jan Küpper"
date: "24. August 2026"
lang: de
geometry: "a4paper, margin=2.4cm"
fontsize: 11pt
linkcolor: blue
toc: true
toc-depth: 2
numbersections: true
---

\newpage

# Worum es in diesem Bericht geht

Dieser Bericht erklärt den kompletten Inhalt des R-Unterrichtsblocks vom
24.08.2026. Er ist so geschrieben, dass er **ohne die Notebooks lesbar** ist:
Jedes Konzept wird erklärt, jeder wichtige Befehl gezeigt und eingeordnet.

Die Unterlagen bestehen aus neun Jupyter-Notebooks:

| Nr | Notebook | Thema |
|----|----------|-------|
| 00 | Setup und Übersicht | Einrichtung, Pakete, Kursplan |
| 01 | R-Grundlagen | Variablen, Datentypen, Vektoren |
| 02 | Datenstrukturen und Data Frames | Tabellen erstellen und auswählen |
| 03 | Datenimport und Bereinigung | CSV, fehlende Werte, Dubletten |
| 04 | Datenanalyse mit dplyr | Filtern, Gruppieren, Kennzahlen |
| 05 | Visualisierung mit ggplot2 | Diagrammtypen und Beschriftung |
| 06 | Statistik, Korrelation, Regression | Kennzahlen und Zusammenhänge |
| 07 | SQL und R | Datenbankzugriff aus R |
| 08 | Abschlussprojekt DPA | Kompletter Analyse-Workflow |

Der rote Faden durch alle neun Notebooks ist immer derselbe Ablauf:

> **Daten beschaffen → prüfen → bereinigen → analysieren → visualisieren → interpretieren**

Dieser Ablauf ist kein R-Thema. Er ist *der* Arbeitsablauf der Daten- und
Prozessanalyse. R ist nur das Werkzeug, mit dem wir ihn diesmal durchlaufen.

\newpage

# Einordnung: Warum jetzt R?

## Die naheliegende Frage

Wir haben 18 Module lang Python gelernt, inklusive Pandas, NumPy, Matplotlib
und Seaborn. Damit lässt sich jede Aufgabe dieses Kurses lösen. Warum also
noch eine zweite Sprache?

Die ehrliche Antwort lautet nicht "R ist besser". Sie ist **historisch**.

## Zwei Sprachen, zwei Herkünfte

**Python** wurde 1991 als *allgemeine* Programmiersprache entworfen -- für
Skripte, Webserver, Automatisierung, alles Mögliche. Datenanalyse kam erst
sehr viel später dazu. Pandas erschien 2008, also 17 Jahre nach der Sprache
selbst. Pandas ist deshalb eine **Bibliothek**, die auf Python aufgesetzt
wurde, kein Bestandteil der Sprache.

**R** wurde 1993 von zwei Statistikern an der Universität Auckland
entwickelt -- ausdrücklich *als Statistiksprache*. Regression, Verteilungen,
statistische Tests, Modellformeln: All das ist in R eingebaut, nicht
nachgerüstet.

## Woran man den Unterschied merkt

Am deutlichsten wird es bei der linearen Regression. In R ist das ein
einziger Befehl mit eigener Sprachsyntax:

```r
modell <- lm(umsatz ~ alter, data = daten)
summary(modell)
```

Die Tilde `~` ist dabei **kein Zeichen aus einer Bibliothek**, sondern ein
Operator der Sprache R. Man liest ihn als "in Abhängigkeit von". In Python
braucht dasselbe entweder `statsmodels` oder `scikit-learn`, mehrere Zeilen
Vorbereitung und deutlich mehr Codegerüst.

## Was das für die DPA-Praxis bedeutet

| | R | Python |
|---|---|---|
| **Stärke** | Statistik, Forschung, Reporting | Automatisierung, Systeme, Produktion |
| **Typischer Einsatz** | Auswertung, Studie, Analysebericht | ETL-Strecke, Web, Machine Learning im Betrieb |
| **Verbreitung** | Wissenschaft, Pharma, Behörden, Banken | Software-Unternehmen, Data Engineering |
| **Grafik** | ggplot2 gilt als Referenz | Matplotlib/Seaborn, gleichwertig nutzbar |

Es ist **kein Entweder-oder**. In vielen Unternehmen existieren beide
nebeneinander: Die Analystin rechnet in R, der Data Engineer baut die
Datenstrecke in Python. Wer beides lesen kann, arbeitet in beiden Welten.

Das ist der eigentliche Lernwert dieses Moduls.

## Die gute Nachricht

**Wir lernen kein neues Denken, nur eine neue Schreibweise.**

Alle Konzepte -- Tabelle, Spalte, Filter, Gruppierung, Kennzahl, Diagramm --
kennen wir bereits aus den Pandas-Modulen. Was sich ändert, ist die Syntax.
Deshalb enthält dieser Bericht durchgehend Übersetzungstabellen von Python
nach R.

\newpage

# Notebook 00 -- Setup und Übersicht

## Ziel

Die Arbeitsumgebung einrichten. Einmalig, danach nie wieder nötig.

## Was ist der IRkernel?

Jupyter Notebooks können verschiedene Sprachen ausführen. Welche Sprache
in einem Notebook läuft, bestimmt der sogenannte **Kernel**. Für Python ist
das `ipykernel`, für R heißt er **IRkernel**.

Ohne installierten IRkernel steht in Jupyter oben rechts nur "Python 3" zur
Auswahl -- ein R-Notebook lässt sich dann gar nicht erst starten.

```r
install.packages("IRkernel")
IRkernel::installspec()
```

Die zweite Zeile meldet den Kernel bei Jupyter an. Danach muss Jupyter neu
gestartet werden, und "R" erscheint in der Kernel-Auswahl.

Der Doppelpunkt-Operator `::` bedeutet dabei: "Nimm die Funktion
`installspec` aus dem Paket `IRkernel`." Man braucht das Paket dafür nicht
mit `library()` zu laden.

## Pakete installieren -- robust

Ein Paket ist in R dasselbe wie eine Bibliothek in Python: gebündelter
Code, den jemand anderes geschrieben hat.

```r
pakete <- c("dplyr", "ggplot2", "readr", "DBI", "RSQLite")

options(repos = c(CRAN = "https://cloud.r-project.org"))

for (p in pakete) {
  if (!requireNamespace(p, quietly = TRUE)) {
    install.packages(p)
  }
}
```

Drei Dinge passieren hier, und alle drei sind bewusst so gebaut:

**`options(repos = ...)`** legt fest, von welchem Server die Pakete geladen
werden. Ohne diese Zeile bricht `install.packages()` in einer frischen
Umgebung mit der Fehlermeldung `trying to use CRAN without setting a mirror`
ab. **CRAN** ist das offizielle Paketarchiv von R -- das Gegenstück zu PyPI
bei Python.

**`requireNamespace()`** prüft, ob ein Paket schon da ist. Nur wenn nicht,
wird installiert. Dadurch kann man die Zelle beliebig oft ausführen, ohne
jedes Mal minutenlang zu warten.

**Die `for`-Schleife** geht die Liste durch. Schleifen gibt es in R genauso
wie in Python -- man braucht sie nur seltener, weil R vektorisiert arbeitet
(dazu gleich mehr in Notebook 01).

## Installieren und Laden sind zwei verschiedene Dinge

Das ist eine häufige Verwechslung:

| Schritt | Befehl | Wie oft? |
|---|---|---|
| **Installieren** | `install.packages("dplyr")` | einmal pro Rechner |
| **Laden** | `library(dplyr)` | in **jeder** neuen R-Sitzung |

In Python entspricht das dem Unterschied zwischen `pip install pandas`
(einmal im Terminal) und `import pandas as pd` (in jedem Skript).

\newpage

# Notebook 01 -- R-Grundlagen

## Ziel

Variablen, Datentypen und Vektoren verstehen. Das Fundament für alles Weitere.

## Rechnen

R ist zunächst ein sehr mächtiger Taschenrechner:

```r
10 + 5
20 * 3
100 / 4
2^8        # Potenz: 256
17 %/% 5   # Ganzzahldivision: 3
17 %% 5    # Rest (Modulo): 2
```

Die Operatoren `%/%` und `%%` sehen ungewohnt aus, machen aber dasselbe wie
`//` und `%` in Python. Sie sind praktisch, wenn man zum Beispiel Minuten in
Stunden und Restminuten zerlegen will.

## Zuweisung: der Pfeil `<-`

```r
alter <- 28
name <- "Ali"
umsatz <- 2450.50
```

**Warum nicht `=`?** Es funktioniert zwar, gilt aber als unsauber. Der Grund:
Innerhalb von Funktionsaufrufen hat `=` bereits eine andere Bedeutung --
dort ordnet es einem Argument einen Wert zu:

```r
round(2450.567, digits = 2)   # hier ist "=" Argumentzuweisung
```

Würde man `=` auch für Variablen benutzen, wären beide Bedeutungen vermischt.
Der Pfeil `<-` macht immer unmissverständlich klar: Hier entsteht eine
Variable. Das ist die Konvention in praktisch jedem R-Code, den man je zu
sehen bekommt.

## Datentypen

```r
class(42L)       # "integer"   -- ganze Zahl
class(42.5)      # "numeric"   -- Kommazahl
class("Hallo")   # "character" -- Text
class(TRUE)      # "logical"   -- Wahrheitswert
```

Das `L` hinter `42L` erzwingt eine echte Ganzzahl. Ohne `L` behandelt R jede
Zahl als `numeric`, also als Kommazahl.

**Warum das in der Praxis zählt:** Wenn eine CSV-Datei eine Zahlenspalte
versehentlich als Text einliest, schlägt jede Rechnung fehl. Und ein Datum,
das als `character` vorliegt, lässt sich nicht chronologisch sortieren --
"2026-01-10" käme vor "2026-01-02", weil alphabetisch sortiert wird. Deshalb
ist `class()` bzw. `str()` immer der erste Blick auf neue Daten.

Umwandeln geht mit den `as.`-Funktionen:

```r
zahl <- as.numeric("1500")   # aus Text wird Zahl
class(zahl)                  # "numeric"
```

## Vektoren -- das zentrale Konzept

Ein Vektor ist eine Reihe gleichartiger Werte. Erzeugt wird er mit `c()`
(für *combine*):

```r
alter <- c(21, 25, 31, 42, 35)

length(alter)   # 5
mean(alter)     # 30.8
median(alter)   # 31
min(alter)      # 21
max(alter)      # 42
```

**Der entscheidende Punkt:** Eine Tabellenspalte ist in R nichts anderes als
ein Vektor. Wer Vektoren versteht, versteht Data Frames.

## Vektorisierung -- der wichtigste Unterschied zu Python

Rechenoperationen wirken in R automatisch auf **alle** Elemente gleichzeitig:

```r
alter + 1        # 22 26 32 43 36  -- alle um 1 erhöht
alter * 2        # 42 50 62 84 70
alter > 30       # FALSE FALSE TRUE TRUE TRUE
```

Man braucht dafür **keine Schleife**. In reinem Python müsste man schreiben:

```python
[a + 1 for a in alter]
```

Wer aus Pandas kommt, kennt das Prinzip aber bereits -- dort verhält sich
eine Series genauso.

Ein besonders nützlicher Trick folgt daraus: `TRUE` zählt in einer Summe als
1, `FALSE` als 0. Damit lässt sich zählen, ohne zu zählen:

```r
sum(alter > 30)   # 3  -- "wie viele sind älter als 30?"
```

## Auswählen -- und die berühmte Falle

```r
alter[1]           # erstes Element
alter[c(1, 3)]     # erstes und drittes
alter[-1]          # ALLE AUSSER dem ersten
alter[alter > 30]  # alle, die größer als 30 sind
```

Zwei Dinge sind hier anders als in Python, und beide erzeugen zuverlässig
Fehler bei Umsteigern:

**1. R zählt ab 1, nicht ab 0.** `alter[1]` ist das erste Element. In Python
wäre `alter[0]` das erste und `alter[1]` das zweite. Das ist die häufigste
Fehlerquelle beim Wechsel und heißt *Off-by-one-Fehler*.

**2. Ein Minus bedeutet "ohne", nicht "von hinten".** `alter[-1]` gibt in R
alle Elemente **außer dem ersten** zurück. In Python wäre `alter[-1]` das
**letzte** Element. Zwei völlig verschiedene Ergebnisse bei identischer
Schreibweise -- und R meldet dabei keinen Fehler.

Das letzte Beispiel, `alter[alter > 30]`, heißt **logisches Indizieren**: Man
schiebt einen Vektor aus `TRUE`/`FALSE` in die Klammer, und R gibt genau die
Positionen zurück, an denen `TRUE` steht. Dieses Muster ist die Grundlage
für das Filtern von Tabellen in Notebook 02.

## Hilfsfunktionen

```r
seq(1, 10, by = 2)   # 1 3 5 7 9
rep("A", 3)          # "A" "A" "A"
round(2450.567, 2)   # 2450.57
sort(alter)          # aufsteigend sortiert
```

## Zusammenfassung Notebook 01

| Befehl | Bedeutung |
|---|---|
| `x <- 5` | Wert zuweisen |
| `class(x)` | Datentyp anzeigen |
| `as.numeric(x)` | in Zahl umwandeln |
| `c(1, 2, 3)` | Vektor erstellen |
| `length(x)` | Anzahl Elemente |
| `mean` `median` `min` `max` `sum` | Kennzahlen |
| `x[1]` | Element auswählen (ab 1!) |
| `x[x > 30]` | logisches Indizieren |

\newpage

# Notebook 02 -- Datenstrukturen und Data Frames

## Ziel

Tabellen erstellen, untersuchen und gezielt Ausschnitte auswählen.

## Der Data Frame

Ein **Data Frame** ist eine Tabelle: Zeilen sind Fälle, Spalten sind
Merkmale. Es ist die zentrale Struktur jeder Datenanalyse und das direkte
Gegenstück zum `DataFrame` in Pandas.

```r
kunden <- data.frame(
  Name = c("Anna", "Peter", "Ali", "Maria", "Lina"),
  Alter = c(23, 35, 28, 41, 31),
  Umsatz = c(1200, 2500, 1800, 3200, 2100)
)
```

Jede Spalte ist ein Vektor. Alle Spalten müssen **gleich lang** sein --
sonst bricht R mit einer Fehlermeldung ab.

## Der Standard-Einstieg in jeden Datensatz

Diese Befehle sollte man reflexartig ausführen, bevor man irgendetwas
rechnet:

```r
str(kunden)      # Struktur: welche Spalten, welche Datentypen?
summary(kunden)  # statistischer Überblick je Spalte
head(kunden)     # die ersten Zeilen -- stimmt das Format?
dim(kunden)      # Zeilen und Spalten
names(kunden)    # Spaltennamen
```

**Warum das wichtig ist:** `str()` deckt Typfehler auf (Zahlen als Text,
Datum als Text). `summary()` zeigt Minimum, Maximum, Mittelwert, Median --
und dabei fallen unmögliche Werte sofort auf. Ein Mindestalter von -3 oder
ein Maximalumsatz von 9.999.999 sind so in Sekunden zu sehen.

In Pandas entspricht `str()` dem `df.info()` und `summary()` dem
`df.describe()`.

## Spalten auswählen

```r
kunden$Name                      # eine Spalte, mit Dollarzeichen
kunden[, c("Name", "Umsatz")]    # mehrere Spalten
```

Das `$` ist der übliche Weg für eine einzelne Spalte. Das Ergebnis ist ein
Vektor -- also genau das, was wir in Notebook 01 gelernt haben.

## Der Klammerzugriff

Das Schema lautet immer: `daten[Zeile, Spalte]`

Lässt man eine Stelle **leer**, bedeutet das "alle":

```r
kunden[1, ]         # erste Zeile, alle Spalten
kunden[, 2]         # alle Zeilen, zweite Spalte
kunden[1:3, ]       # Zeilen 1 bis 3
kunden[2, "Name"]   # gezielte einzelne Zelle
```

Das **Komma ist entscheidend**. `kunden[1, ]` ist die erste Zeile,
`kunden[, 1]` ist die erste Spalte. Wer das Komma vergisst, bekommt etwas
anderes als erwartet.

## Zeilen filtern

Hier zahlt sich das logische Indizieren aus Notebook 01 aus:

```r
kunden[kunden$Umsatz > 2000, ]
kunden[kunden$Alter >= 30, ]
```

Gelesen: "Nimm aus `kunden` alle Zeilen, bei denen die Spalte `Umsatz`
größer als 2000 ist -- und alle Spalten dazu."

Mehrere Bedingungen verknüpft man mit:

- `&` für **und** (beide müssen zutreffen)
- `|` für **oder** (mindestens eine muss zutreffen)

```r
kunden[kunden$Umsatz > 1500 & kunden$Alter < 35, ]
kunden[kunden$Alter < 25 | kunden$Umsatz > 3000, ]
```

Diese Schreibweise ist "Base R" -- also R ohne Zusatzpakete. Sie ist
umständlich, weil `kunden$` ständig wiederholt werden muss. Genau dieses
Problem löst `dplyr` in Notebook 04.

## Spalten hinzufügen und sortieren

```r
kunden$Jahresumsatz <- kunden$Umsatz * 12   # neue Spalte
kunden[order(-kunden$Umsatz), ]             # absteigend sortieren
```

`order()` gibt die *Reihenfolge der Positionen* zurück, nicht die Werte
selbst. Das Minuszeichen dreht die Sortierung um.

## Faktoren -- Kategorien in R

Kategorien wie Abteilung, Region oder Status speichert R als **Faktor**:

```r
abteilung <- factor(c("IT", "Vertrieb", "IT", "Support", "Vertrieb"))

levels(abteilung)   # "IT" "Support" "Vertrieb" -- die möglichen Werte
table(abteilung)    # Häufigkeit jeder Kategorie
```

Ein Faktor ist mehr als nur Text: R speichert intern die Liste der
**erlaubten Werte** (die *Levels*). Das hat zwei Vorteile: Es spart Speicher,
und Diagramme sowie Gruppierungen wissen dadurch von selbst, welche
Kategorien es gibt.

Das Gegenstück in Pandas ist der Datentyp `category` -- bekannt aus
Modul 11 und Modul 14 (Speicheroptimierung).

`table()` ist übrigens eines der nützlichsten Werkzeuge überhaupt: Es zählt
Häufigkeiten und ist damit das Gegenstück zu `value_counts()` in Pandas.

## Zusammenfassung Notebook 02

| Befehl | Bedeutung |
|---|---|
| `data.frame(...)` | Tabelle erstellen |
| `str()` / `summary()` | Standard-Einstieg |
| `nrow()` `ncol()` `dim()` | Größe |
| `daten$Spalte` | eine Spalte |
| `daten[Zeile, Spalte]` | gezielter Zugriff |
| `daten[daten$X > 5, ]` | filtern |
| `order()` | sortieren |
| `factor()` / `levels()` | Kategorien |
| `table()` | Häufigkeiten zählen |

\newpage

# Notebook 03 -- Datenimport und Datenbereinigung

## Ziel

Daten einlesen, Qualitätsprobleme erkennen und begründet beheben.

## Warum dieses Kapitel das wichtigste ist

In echten Projekten geht der größte Teil der Zeit **nicht** in die Analyse,
sondern in die Bereinigung. Der Grund ist einfach: Eine Analyse auf
fehlerhaften Daten liefert fehlerfreie Zahlen -- die aber falsch sind. Und
das fällt niemandem auf, weil nichts abstürzt.

## Fehlende Werte: `NA`

`NA` steht in R für *not available*. Es ist nicht dasselbe wie 0 und nicht
dasselbe wie ein leerer Text -- es bedeutet: "Wir wissen es nicht."

```r
colSums(is.na(daten))                    # Anzahl NA je Spalte
round(colMeans(is.na(daten)) * 100, 1)   # Anteil NA in Prozent
```

`is.na()` gibt eine Tabelle aus `TRUE`/`FALSE` zurück. Weil `TRUE` als 1
zählt, ergibt `colSums()` daraus direkt die Anzahl je Spalte -- wieder
dasselbe Prinzip wie in Notebook 01.

## Die gefährlichste Eigenschaft von NA

```r
mean(daten$Umsatz)                 # NA  !!
mean(daten$Umsatz, na.rm = TRUE)   # 1920
```

**Sobald ein einziger Wert fehlt, ist das gesamte Ergebnis `NA`.** R gibt
dabei weder Warnung noch Fehler aus -- nur `NA` statt einer Zahl. Man muss
`na.rm = TRUE` ("NA remove") explizit setzen.

**Der Vergleich mit Pandas ist hier lehrreich**, weil beide Sprachen es
genau andersherum machen:

| | R | Pandas |
|---|---|---|
| Voreinstellung | rechnet **nicht**, gibt `NA` | ignoriert `NaN` stillschweigend |
| Man sieht das Problem | sofort | gar nicht |
| Risiko | man vergisst `na.rm` und bekommt kein Ergebnis | man bekommt ein Ergebnis auf unbekannt vielen Zeilen |

**Beide Voreinstellungen sind gefährlich, aber auf entgegengesetzte Art.**
R ist dabei die ehrlichere Variante: Ein `NA` als Ergebnis zwingt zum
Hinsehen. Ein stillschweigend berechneter Mittelwert über 60 % der Daten
nicht.

## Strategien für fehlende Werte

Es gibt keine allgemein richtige Lösung. Die Entscheidung ist **fachlich**,
nicht technisch:

| Strategie | Wann sinnvoll | Risiko |
|---|---|---|
| Zeile löschen (`na.omit`) | wenige Fälle betroffen | Datenverlust, mögliche Verzerrung |
| Median einsetzen | Werte streuen, Ausreißer vorhanden | Streuung wird künstlich kleiner |
| Mittelwert einsetzen | Werte gleichmäßig verteilt | reagiert selbst auf Ausreißer |
| So lassen | das Fehlen ist selbst eine Information | jede Rechnung braucht `na.rm` |

```r
# Variante A: Zeilen entfernen
daten_ohne_na <- na.omit(daten)
nrow(daten)          # vorher
nrow(daten_ohne_na)  # nachher -- wie viel haben wir verloren?
```

```r
# Variante B: Median einsetzen
daten_gefuellt <- daten   # auf einer Kopie arbeiten!
daten_gefuellt$Alter[is.na(daten_gefuellt$Alter)] <-
  median(daten_gefuellt$Alter, na.rm = TRUE)
```

Die zweite Zeile sieht kompliziert aus, ist aber nur die Kombination aus
zwei bekannten Dingen: `daten$Alter[BEDINGUNG] <- WERT` bedeutet "setze an
allen Positionen, wo die Bedingung zutrifft, diesen Wert ein".

**Wichtig ist der Vergleich `nrow()` vorher/nachher.** Wer 6 von 10 Zeilen
löscht, hat kein bereinigtes Dataset mehr, sondern ein anderes.

## Dubletten

```r
sum(duplicated(daten))     # wie viele Dubletten?
daten[duplicated(daten), ] # welche sind es?
daten_bereinigt <- unique(daten)
```

`duplicated()` markiert jede Zeile, die **vorher schon einmal vorkam** --
das erste Auftreten bleibt also `FALSE`. Genau deshalb funktioniert
`unique()`: Es behält jeweils das erste Exemplar.

## Uneinheitliche Texte -- der unsichtbare Fehler

Das ist der tückischste Fall im ganzen Kapitel:

```r
table(daten$Ort)
# "Köln"  "koeln "  "Bonn"  "BONN"
```

Für einen Menschen sind das zwei Städte. Für R sind es **vier verschiedene
Kategorien**. Eine Gruppierung nach Ort liefert damit vier Zeilen statt zwei
-- und nichts sieht dabei nach einem Fehler aus. Die Zahlen sind einfach
still falsch.

```r
daten$Ort <- trimws(daten$Ort)   # Leerzeichen am Rand entfernen
daten$Ort <- tolower(daten$Ort)  # alles klein schreiben
```

Danach bleiben immer noch `koeln` und `köln` getrennt. Diese Fälle muss man
**fachlich** entscheiden und gezielt ersetzen:

```r
daten$Ort[daten$Ort == "koeln"] <- "köln"
```

Man beachte: `==` mit zwei Gleichheitszeichen ist der **Vergleich**, `<-`
ist die **Zuweisung**. Genau wie in Python.

## Ausreißer erkennen

```r
boxplot(daten$Umsatz, main = "Umsatz", ylab = "Euro")

grenzen <- quantile(daten$Umsatz, c(0.25, 0.75))
iqr <- grenzen[2] - grenzen[1]
untere_grenze <- grenzen[1] - 1.5 * iqr
obere_grenze  <- grenzen[2] + 1.5 * iqr
```

Die **1,5-fache IQR-Regel** ist die Standardmethode: Der IQR
(*Interquartilsabstand*) ist der Bereich, in dem die mittleren 50 % der
Werte liegen. Alles, was mehr als das 1,5-fache davon außerhalb liegt, gilt
als auffällig.

**Wichtig für die DPA:** Ein Ausreißer ist **nicht automatisch ein Fehler**.
Ein Umsatz von 50.000 € kann ein Tippfehler sein -- oder der eine
Großkunde, um den es eigentlich geht. Wer ihn kommentarlos löscht,
manipuliert das Ergebnis. Erst anschauen, dann fachlich entscheiden, und die
Entscheidung dokumentieren.

## CSV importieren

```r
daten <- read.csv("kunden.csv")    # Komma als Trenner
daten <- read.csv2("kunden.csv")   # Semikolon + Dezimalkomma (deutsch)

library(readr)
daten <- read_csv("kunden.csv")    # moderner, meldet erkannte Typen
```

**Deutsche CSV-Dateien sind ein Klassiker für Ärger:**

| Problem | Ursache | Lösung |
|---|---|---|
| Alles in einer Spalte | Trennzeichen ist `;` | `read.csv2()` |
| Zahlen werden zu Text | Dezimalkomma `1.234,56` | `dec = ","` |
| Umlaute werden zu Fragezeichen | falsche Zeichenkodierung | `encoding = "UTF-8"` |

Der Grund: Excel schreibt im deutschen Sprachraum standardmäßig Semikolon
als Trenner, weil das Komma dort schon als Dezimalzeichen belegt ist.

## Die goldene Regel

> **Nie die Rohdaten überschreiben.** Immer auf einer Kopie arbeiten und
> jeden Schritt dokumentieren.

In einem echten DPA-Projekt muss nachvollziehbar sein, welche Änderung wann
und **warum** gemacht wurde. Das ist keine Formsache: Wenn ein Ergebnis
angezweifelt wird, ist die Bereinigungsdokumentation die einzige Möglichkeit
zu zeigen, dass sauber gearbeitet wurde.

## Zusammenfassung Notebook 03

| Befehl | Bedeutung |
|---|---|
| `colSums(is.na(daten))` | fehlende Werte zählen |
| `mean(x, na.rm = TRUE)` | rechnen trotz NA |
| `na.omit(daten)` | Zeilen mit NA entfernen |
| `duplicated()` / `unique()` | Dubletten finden / entfernen |
| `trimws()` / `tolower()` | Texte vereinheitlichen |
| `boxplot()` / `quantile()` / `IQR()` | Ausreißer |
| `read.csv()` / `read.csv2()` | CSV einlesen |
| `write.csv()` | CSV speichern |

\newpage

# Notebook 04 -- Datenanalyse mit dplyr

## Ziel

Der eigentliche Analyse-Werkzeugkasten. Filtern, auswählen, sortieren,
rechnen, gruppieren.

## Was ist dplyr?

`dplyr` ist Teil des **tidyverse**, einer Sammlung aufeinander abgestimmter
R-Pakete für Datenanalyse. Es löst das Problem aus Notebook 02: Base R ist
korrekt, aber schwer lesbar.

Derselbe Filter in beiden Schreibweisen:

```r
kunden[kunden$Umsatz > 2000, ]        # Base R
filter(kunden, Umsatz > 2000)          # dplyr
```

Der Unterschied wirkt bei einer Zeile klein. Bei fünf verketteten Schritten
ist er der Unterschied zwischen lesbar und unlesbar.

## Die Pipe `%>%`

Die Pipe ist das Herzstück. Sie gibt das Ergebnis des vorherigen Schritts an
den nächsten weiter. Man liest sie als **"... und dann ..."**:

```r
kunden %>%
  filter(Umsatz > 2000) %>%
  arrange(desc(Umsatz))
```

Gelesen: "Nimm `kunden`, **und dann** filtere auf Umsatz über 2000,
**und dann** sortiere absteigend."

Das entspricht exakt der Method-Chain in Pandas:

```python
(df[df["Umsatz"] > 2000]
   .sort_values("Umsatz", ascending=False))
```

**Aktuell und wichtig zu wissen:** Seit R 4.1 (2021) gibt es zusätzlich den
eingebauten Pipe-Operator. Er wird als Größer-Zeichen hinter einem
senkrechten Strich geschrieben und funktioniert fast identisch, braucht aber
kein Paket:

```r
kunden |> filter(Umsatz > 2000)   # nativer R-Pipe
kunden %>% filter(Umsatz > 2000)  # dplyr-Pipe -- gleiches Ergebnis
```

Beide sind korrekt. In Lehrbüchern und in diesem Kurs steht meist `%>%`,
in neuerem Code sieht man zunehmend den nativen Operator.

## Die fünf Grundbefehle

### filter() -- Zeilen auswählen

```r
kunden %>% filter(Umsatz > 2000)
kunden %>% filter(Umsatz > 1500, Alter < 35)   # Komma = UND
kunden %>% filter(Abteilung == "IT" | Abteilung == "Support")
```

Man beachte: Innerhalb von `filter()` schreibt man die Spalte **ohne**
`kunden$`. dplyr weiß, in welcher Tabelle es sucht. Genau das macht den Code
so viel kürzer.

### select() -- Spalten auswählen

```r
kunden %>% select(Name, Abteilung, Umsatz)
kunden %>% select(-Alter)              # alles außer Alter
```

### arrange() -- Sortieren

```r
kunden %>% arrange(desc(Umsatz))       # desc = absteigend
```

### mutate() -- Neue Spalten berechnen

```r
kunden %>%
  mutate(
    Jahresumsatz = Umsatz * 12,
    Kategorie = ifelse(Umsatz >= 2000, "A-Kunde", "B-Kunde")
  )
```

`ifelse()` ist die Wenn-Dann-Sonst-Funktion: erst die Bedingung, dann der
Wert bei `TRUE`, dann der Wert bei `FALSE`. Sie arbeitet vektorisiert, wirkt
also auf alle Zeilen gleichzeitig.

### group_by() + summarise() -- das Herzstück

```r
kunden %>%
  group_by(Abteilung) %>%
  summarise(
    Durchschnitt = mean(Umsatz),
    Gesamtumsatz = sum(Umsatz),
    Anzahl = n(),
    .groups = "drop"
  )
```

Das ist das Gegenstück zu `groupby().agg()` in Pandas und zu `GROUP BY` in
SQL. Der Ablauf ist immer:

1. `group_by()` teilt die Tabelle gedanklich in Gruppen
2. `summarise()` berechnet je Gruppe eine Kennzahl
3. Ergebnis: eine Zeile pro Gruppe

`n()` zählt die Zeilen in der jeweiligen Gruppe.

**Zu `.groups = "drop"`:** Ohne diese Angabe bleibt das Ergebnis intern
gruppiert, und dplyr gibt bei jeder Ausführung eine Meldung aus. `"drop"`
hebt die Gruppierung nach der Berechnung auf -- das ist fast immer das, was
man will, und die Meldung verschwindet.

**Wichtig:** `group_by()` allein verändert sichtbar nichts. Erst zusammen mit
`summarise()` entsteht die Auswertung.

## Alles kombinieren

Hier zeigt sich, warum die Pipe existiert -- ein Gedankengang, ein Block:

```r
kunden %>%
  filter(Alter < 40) %>%
  mutate(Jahresumsatz = Umsatz * 12) %>%
  group_by(Abteilung) %>%
  summarise(
    Anzahl = n(),
    Gesamt = sum(Jahresumsatz),
    .groups = "drop"
  ) %>%
  arrange(desc(Gesamt))
```

Sechs Schritte, von oben nach unten lesbar wie ein Satz.

## Weitere nützliche Befehle

```r
kunden %>% count(Abteilung)            # Häufigkeit je Kategorie
kunden %>% slice_max(Umsatz, n = 3)    # die drei größten
kunden %>% distinct(Abteilung)         # eindeutige Werte
kunden %>% rename(Mitarbeiter = Name)  # Spalte umbenennen
```

## Zusammenfassung Notebook 04

| dplyr | Bedeutung | Pandas |
|---|---|---|
| `filter()` | Zeilen auswählen | boolesche Maske |
| `select()` | Spalten auswählen | `df[[...]]` |
| `arrange()` | sortieren | `sort_values()` |
| `mutate()` | neue Spalte | Zuweisung |
| `group_by()` + `summarise()` | Kennzahl je Gruppe | `groupby().agg()` |
| `n()` | Anzahl in der Gruppe | `size()` |
| `count()` | Häufigkeiten | `value_counts()` |

\newpage

# Notebook 05 -- Visualisierung mit ggplot2

## Ziel

Daten grafisch untersuchen und Ergebnisse verständlich darstellen.

## Die Grundidee: Grammar of Graphics

`ggplot2` folgt einem festen Bauplan. Man setzt ein Diagramm aus
**Schichten** zusammen, die mit `+` verbunden werden:

```r
ggplot(DATEN, aes(x = ..., y = ...)) +   # 1. Daten und Achsen
  geom_XXX() +                            # 2. Diagrammart
  labs(...) +                             # 3. Beschriftung
  theme_minimal()                         # 4. Aussehen
```

Die beiden zentralen Begriffe:

**`aes()`** steht für *aesthetics* und legt fest, welche Spalte auf welche
grafische Eigenschaft abgebildet wird -- x-Achse, y-Achse, Farbe, Größe.
Alles, was von den **Daten abhängt**, gehört in `aes()`.

**`geom_`** bestimmt die Darstellungsform. Alles, was **fest** ist (eine
feste Farbe, eine feste Größe), gehört außerhalb von `aes()` in das
`geom_`.

Dieser Unterschied ist die häufigste Verwirrung bei ggplot2:

```r
geom_point(color = "blue")               # alle Punkte blau (fest)
geom_point(aes(color = Abteilung))       # Farbe NACH Abteilung (datenabhängig)
```

## Die fünf Diagrammtypen

### Streudiagramm -- Zusammenhang zweier Zahlen

```r
ggplot(kunden, aes(x = Alter, y = Umsatz)) +
  geom_point(size = 3, color = "steelblue") +
  labs(title = "Zusammenhang zwischen Alter und Umsatz",
       x = "Alter in Jahren", y = "Umsatz in Euro") +
  theme_minimal()
```

### Balkendiagramm -- Werte vergleichen

```r
ggplot(kunden, aes(x = reorder(Name, -Umsatz), y = Umsatz, fill = Abteilung)) +
  geom_col() +
  labs(title = "Umsatz je Kunde", x = "Kunde", y = "Umsatz in Euro")
```

`reorder(Name, -Umsatz)` sortiert die Balken nach Größe statt alphabetisch.
Das ist fast immer die bessere Darstellung, weil das Auge dann sofort die
Rangfolge sieht.

**Die wichtigste Falle in diesem Notebook:**

| Befehl | Was er tut |
|---|---|
| `geom_col()` | zeichnet die Werte, **die in den Daten stehen** |
| `geom_bar()` | **zählt**, wie oft eine Kategorie vorkommt |

Wer eine fertige Umsatzspalte hat und `geom_bar()` nimmt, bekommt ein
sinnloses Diagramm -- **ohne Fehlermeldung**. Es zeigt dann nämlich, wie oft
jeder Name vorkommt (nämlich einmal), nicht den Umsatz.

### Histogramm -- Verteilung einer Zahl

```r
ggplot(kunden, aes(x = Umsatz)) +
  geom_histogram(bins = 5, fill = "steelblue", color = "white")
```

Das Histogramm teilt den Wertebereich in Klassen (*bins*) und zählt, wie
viele Werte in jede Klasse fallen. Es beantwortet die Frage: Liegen die
Werte eng beieinander, gleichmäßig verteilt, oder gibt es Häufungen?

### Boxplot -- Gruppen vergleichen

```r
ggplot(kunden, aes(x = Abteilung, y = Umsatz, fill = Abteilung)) +
  geom_boxplot()
```

Der Boxplot ist das wichtigste Werkzeug beim Gruppenvergleich. Er zeigt in
einer Grafik: Median (Strich in der Box), die mittleren 50 % (die Box), die
Spannweite (die Striche) und Ausreißer (einzelne Punkte).

### Liniendiagramm -- Entwicklung über die Zeit

```r
ggplot(verkauf, aes(x = Datum, y = Umsatz)) +
  geom_line() + geom_point()
```

## Welches Diagramm wofür?

| Frage | Diagramm | geom |
|---|---|---|
| Wie hängen zwei Zahlen zusammen? | Streudiagramm | `geom_point()` |
| Wie groß ist der Wert je Kategorie? | Balken | `geom_col()` |
| Wie oft kommt eine Kategorie vor? | Balken (gezählt) | `geom_bar()` |
| Wie verteilen sich die Werte? | Histogramm | `geom_histogram()` |
| Wie unterscheiden sich Gruppen? | Boxplot | `geom_boxplot()` |
| Wie entwickelt sich etwas über Zeit? | Linie | `geom_line()` |

## Speichern

```r
ggsave("umsatz.png", plot = diagramm, width = 8, height = 5, dpi = 150)
```

## Der wichtigste Satz zu diesem Kapitel

> Ein Diagramm ohne Achsenbeschriftung ist in einem Bericht wertlos.

Ein Diagramm ist kein Schmuck, sondern ein **Argument**. Es muss ohne
mündliche Erklärung verständlich sein. Titel, Achsenbeschriftung und
Einheiten gehören deshalb immer dazu -- `labs()` ist kein Extra, sondern
Pflichtbestandteil.

## Vergleich mit Seaborn

| Diagramm | Seaborn | ggplot2 |
|---|---|---|
| Streudiagramm | `sns.scatterplot(data=df, x="a", y="b")` | `ggplot(df, aes(a, b)) + geom_point()` |
| Balken (Werte) | `sns.barplot(...)` | `+ geom_col()` |
| Histogramm | `sns.histplot(...)` | `+ geom_histogram()` |
| Boxplot | `sns.boxplot(...)` | `+ geom_boxplot()` |
| Titel | `plt.title()` | `+ labs(title = ...)` |
| Speichern | `plt.savefig()` | `ggsave()` |

Seaborn versteckt die Grammar of Graphics hinter fertigen Funktionen.
ggplot2 legt sie offen. Deshalb wirkt ggplot2 am Anfang umständlicher --
und ist dafür beliebig kombinierbar, sobald man das Prinzip verstanden hat.

\newpage

# Notebook 06 -- Statistik, Korrelation und Regression

## Ziel

Statistische Kennzahlen berechnen und Zusammenhänge untersuchen. Hier
spielt R seine eigentliche Stärke aus.

## Kennzahlen

```r
umsatz <- c(1200, 2500, 1800, 3200, 2100, 1600, 2800, 3500)

mean(umsatz)      # Mittelwert
median(umsatz)    # der mittlere Wert
sd(umsatz)        # Standardabweichung
var(umsatz)       # Varianz
quantile(umsatz)  # Viertelwerte
IQR(umsatz)       # Streuung der mittleren 50 %
range(umsatz)     # kleinster und größter Wert
```

## Mittelwert oder Median?

Das ist eine der prüfungsrelevantesten Fragen des ganzen Moduls.

```r
mit_ausreisser <- c(umsatz, 50000)

mean(mit_ausreisser)     # springt stark nach oben
median(mit_ausreisser)   # bleibt fast stabil
```

**Der Mittelwert reagiert auf jeden einzelnen Extremwert, der Median nicht.**

Der Grund: Der Mittelwert verrechnet alle Werte miteinander. Der Median
schaut nur, welcher Wert in der Mitte steht -- wie groß der größte Wert ist,
spielt dabei keine Rolle.

**Für die DPA heißt das:** Bei Umsätzen, Gehältern und Bearbeitungszeiten
ist der Median meist die ehrlichere Kennzahl. Diese Größen haben typisch
wenige sehr hohe Werte, die den Mittelwert nach oben ziehen. Ein
"Durchschnittsgehalt", das über dem liegt, was 80 % der Leute verdienen,
ist zwar rechnerisch korrekt, aber irreführend.

## Streuung interpretieren

Die Standardabweichung sagt, wie weit die Werte typischerweise vom
Mittelwert entfernt liegen. Sie allein ist aber schwer einzuordnen -- ist
eine Standardabweichung von 800 viel oder wenig?

```r
round(sd(umsatz) / mean(umsatz) * 100, 1)   # Variationskoeffizient in %
```

Der **Variationskoeffizient** setzt die Streuung ins Verhältnis zum
Mittelwert. Er ist dadurch vergleichbar zwischen verschiedenen Größen --
etwa zwischen Umsätzen in Euro und Bearbeitungszeiten in Minuten.

**Warum Streuung überhaupt zählt:** Zwei Prozesse mit identischem
Mittelwert können völlig verschieden sein. Bearbeitungszeiten von
(10, 10, 10) und (2, 10, 18) haben denselben Mittelwert 10 -- aber nur der
erste Prozess ist planbar. In der Prozessanalyse ist die Streuung oft
wichtiger als der Mittelwert.

## Korrelation

Die Korrelation beschreibt Stärke und Richtung eines **linearen**
Zusammenhangs. Sie liegt immer zwischen -1 und +1:

| Wert | Bedeutung |
|---|---|
| nahe +1 | starker gleichläufiger Zusammenhang |
| nahe 0 | kein linearer Zusammenhang |
| nahe -1 | starker gegenläufiger Zusammenhang |

Faustregel: ab etwa 0,7 spricht man von einem starken Zusammenhang.

```r
cor(alter, umsatz)     # die Korrelationszahl
cor.test(alter, umsatz) # zusätzlich mit p-Wert
```

`cor.test()` beantwortet die Frage: Könnte dieser Zusammenhang auch reiner
Zufall sein? Ein **p-Wert unter 0,05** gilt üblicherweise als "statistisch
signifikant" -- die Wahrscheinlichkeit, dass so ein Ergebnis rein zufällig
entsteht, liegt dann unter 5 %.

**Wichtige Einschränkung:** Die Korrelation misst nur **lineare**
Zusammenhänge. Ein perfekter U-förmiger Zusammenhang kann eine Korrelation
von 0 haben. Deshalb gilt: **Immer zuerst zeichnen, dann rechnen.**

```r
ggplot(daten, aes(x = alter, y = umsatz)) +
  geom_point(size = 3) +
  geom_smooth(method = "lm", formula = y ~ x)
```

`geom_smooth(method = "lm")` legt die Regressionsgerade über die Punkte.
Die Angabe `formula = y ~ x` ist nicht zwingend, verhindert aber eine
Konsolenmeldung.

## Lineare Regression

```r
modell <- lm(umsatz ~ alter, data = daten)
summary(modell)
```

`lm` steht für *linear model*. Die Formelschreibweise `umsatz ~ alter` liest
man als **"Umsatz in Abhängigkeit von Alter"**. Links steht, was erklärt
werden soll (die abhängige Variable), rechts, womit erklärt wird (die
unabhängige Variable).

### Die Ausgabe lesen

| Stelle | Bedeutung |
|---|---|
| `(Intercept)` | Achsenabschnitt: Wert bei x = 0 (oft ohne fachlichen Sinn) |
| `alter` unter `Estimate` | Steigung: um so viel steigt der Umsatz je Lebensjahr |
| `Pr(>\|t\|)` | p-Wert: unter 0,05 = statistisch bedeutsam |
| `Multiple R-squared` | Bestimmtheitsmaß: Anteil erklärter Streuung |

**Das Bestimmtheitsmaß R²** ist die zentrale Kennzahl. Ein Wert von 0,80
bedeutet: 80 % der Schwankung im Umsatz lassen sich durch das Alter
erklären. Die restlichen 20 % kommen von etwas anderem.

```r
coef(modell)                # Steigung und Achsenabschnitt
summary(modell)$r.squared   # Bestimmtheitsmaß gezielt herausholen
```

### Vorhersage

```r
neue_kunden <- data.frame(alter = c(30, 50))
predict(modell, newdata = neue_kunden)
```

**Wichtige Warnung:** Eine Vorhersage für Alter 80 wäre unseriös. Im
Datensatz kommen nur Werte zwischen 23 und 45 vor. Außerhalb dieses Bereichs
gilt das Modell nicht -- das nennt man **Extrapolation**, und sie ist einer
der häufigsten Fehler in Analysen.

## Korrelation ist keine Kausalität

Das ist der wichtigste Satz des gesamten Moduls.

Für **jeden** gefundenen Zusammenhang gibt es mindestens drei Erklärungen:

1. **Ursache** -- A beeinflusst tatsächlich B
2. **Umgekehrte Richtung** -- in Wirklichkeit beeinflusst B das A
3. **Dritte Größe** -- C beeinflusst sowohl A als auch B

Beim Beispiel Alter/Umsatz ist Erklärung 3 die naheliegendste: Ältere
Mitarbeiter haben meist mehr **Berufserfahrung** und oft eine höhere
**Position**. Nicht das Alter erzeugt den Umsatz, sondern das, was mit dem
Alter zusammen auftritt.

**Die praktische Konsequenz:** Die Aussage "Wenn wir ältere Mitarbeiter
einstellen, steigt unser Umsatz" ist aus diesen Daten **nicht** ableitbar.
Ein neu eingestellter 50-Jähriger ohne Branchenerfahrung bringt die
Erfahrung eben nicht mit.

Dazu kommt: Bei nur acht Datenpunkten ist jede Aussage vorläufig. Die
Stichprobengröße gehört in jeden Bericht.

## Zusammenfassung Notebook 06

| Befehl | Bedeutung |
|---|---|
| `mean()` / `median()` | Mittelwert / Median |
| `sd()` / `var()` / `IQR()` | Streuungsmaße |
| `quantile()` / `range()` | Verteilung |
| `cor(x, y)` | Korrelation (-1 bis +1) |
| `cor.test(x, y)` | Korrelation mit p-Wert |
| `lm(y ~ x, data = ...)` | lineare Regression |
| `summary(modell)` | Modellergebnis |
| `predict(modell, newdata)` | Vorhersage |

\newpage

# Notebook 07 -- SQL und R

## Ziel

Daten aus einer Datenbank lesen und in R weiterverarbeiten.

## Warum diese Kombination?

In Unternehmen liegen Daten fast nie als CSV-Datei, sondern in einer
**Datenbank**. Die Arbeitsteilung ist dabei fast immer dieselbe:

| Schritt | Werkzeug | Warum |
|---|---|---|
| Auswählen, filtern, vorverdichten | **SQL** | die Datenbank ist darin schnell |
| Analysieren, rechnen, visualisieren | **R** | dafür ist SQL nicht gemacht |

**Faustregel: Möglichst wenig Daten aus der Datenbank holen.** Lieber schon
dort filtern und gruppieren. Der Grund ist die Übertragung: Eine Million
Rohzeilen über das Netz zu ziehen, um daraus zehn Summen zu bilden, ist
Verschwendung. Besser die Datenbank die Summen rechnen lassen und zehn
Zeilen übertragen.

Das ist exakt dieselbe Überlegung wie bei **ETL vs. ELT** aus Modul 18.

## Verbindung aufbauen

```r
library(DBI)
library(RSQLite)

con <- dbConnect(SQLite(), ":memory:")
```

`DBI` ist die einheitliche Schnittstelle, `RSQLite` der konkrete Treiber für
SQLite. Der Aufbau ist bewusst zweigeteilt: Wechselt man später von SQLite
auf PostgreSQL oder MySQL, tauscht man nur den Treiber aus -- der restliche
Code bleibt gleich.

`":memory:"` erzeugt eine Datenbank im Arbeitsspeicher, die nach dem
Schließen wieder verschwindet. Ideal zum Üben. In der Praxis stünde hier ein
Dateipfad oder ein Serverzugang.

## Unbekannte Datenbank erkunden

```r
dbListTables(con)             # welche Tabellen gibt es?
dbListFields(con, "kunden")   # welche Spalten hat die Tabelle?
```

Diese beiden Befehle sind der Einstieg in **jede** fremde Datenbank.

## Die zwei zentralen Befehle

| Befehl | Wofür | Rückgabe |
|---|---|---|
| `dbGetQuery(con, sql)` | `SELECT` -- Daten holen | Data Frame |
| `dbExecute(con, sql)` | `CREATE`, `INSERT`, `UPDATE` | Anzahl betroffener Zeilen |

```r
daten <- dbGetQuery(con, "SELECT * FROM kunden")
class(daten)   # "data.frame"
```

**Der entscheidende Punkt:** `dbGetQuery()` gibt einen ganz normalen Data
Frame zurück. Ab dieser Zeile ist alles wieder R -- dplyr, ggplot2,
Statistik, alles funktioniert wie gewohnt.

## SQL und dplyr sind dasselbe Denken

| Aufgabe | SQL | dplyr |
|---|---|---|
| Spalten wählen | `SELECT name, umsatz` | `select(name, umsatz)` |
| Zeilen filtern | `WHERE umsatz > 1500` | `filter(umsatz > 1500)` |
| Sortieren | `ORDER BY umsatz DESC` | `arrange(desc(umsatz))` |
| Gruppieren | `GROUP BY abteilung` | `group_by(abteilung)` |
| Zusammenfassen | `SUM(umsatz)` | `summarise(sum(umsatz))` |
| Anzahl | `COUNT(*)` | `n()` |
| Nach Gruppierung filtern | `HAVING` | `filter()` nach `summarise()` |

Die Ähnlichkeit ist kein Zufall: dplyr wurde bewusst an SQL angelehnt.

Der Unterschied zwischen `WHERE` und `HAVING` ist prüfungsrelevant:
`WHERE` filtert **vor** dem Gruppieren einzelne Zeilen, `HAVING` filtert
**nach** dem Gruppieren fertige Gruppen.

## Sichere Abfragen mit Platzhaltern

```r
grenze <- 2000

dbGetQuery(con,
  "SELECT name, umsatz FROM kunden WHERE umsatz > ?",
  params = list(grenze))
```

Werte **nie** per Textverkettung in eine SQL-Abfrage einbauen. Das ist die
Ursache von **SQL-Injection**: Wenn ein Wert aus einer Benutzereingabe
stammt, kann darin selbst SQL stecken, das dann mit ausgeführt wird. Der
Platzhalter `?` verhindert das, weil der Wert getrennt übertragen und nie
als Befehl interpretiert wird.

Dasselbe Prinzip kennen wir aus Modul 08 mit `sqlite3` in Python.

## Der komplette Workflow

```r
auswertung <- dbGetQuery(con, "SELECT abteilung, umsatz FROM kunden") %>%
  group_by(abteilung) %>%
  summarise(Anzahl = n(), Gesamtumsatz = sum(umsatz), .groups = "drop") %>%
  arrange(desc(Gesamtumsatz))
```

Datenbank → SQL → R → Analyse, in einem einzigen Ausdruck.

## Verbindung schließen

```r
dbDisconnect(con)
```

**Pflicht, nicht Kür.** Eine offene Verbindung belegt Ressourcen auf dem
Server. Bei einem Übungsnotebook merkt man das nicht -- auf einem
Produktivsystem mit begrenzter Verbindungsanzahl schon.

In Python erledigt ein `with`-Block das oft automatisch. In R muss man selbst
daran denken.

## Vergleich mit Python

| Aufgabe | Python | R |
|---|---|---|
| Verbinden | `sqlite3.connect("x.db")` | `dbConnect(SQLite(), "x.db")` |
| Abfrage → Tabelle | `pd.read_sql_query(sql, con)` | `dbGetQuery(con, sql)` |
| Tabellen auflisten | `sqlite_master` abfragen | `dbListTables(con)` |
| Tabelle schreiben | `df.to_sql("tab", con)` | `dbWriteTable(con, "tab", df)` |
| Schließen | `con.close()` | `dbDisconnect(con)` |

**Das SQL selbst ist identisch.** Nur die Klammer drumherum wechselt.

\newpage

# Notebook 08 -- Abschlussprojekt

## Das Szenario

Rolle: Daten- und Prozessanalyst in einem Unternehmen. Die Geschäftsleitung
will wissen:

- Welche Produkte erzeugen den meisten Umsatz?
- Welche Regionen sind besonders stark?
- Wie entwickelt sich der Umsatz?
- Gibt es auffällige oder fehlerhafte Daten?
- Welche Maßnahmen lassen sich ableiten?

Datensatz: zehn Verkaufsvorgänge mit Datum, Region, Produkt, Menge, Preis.

## Der Ablauf

| Schritt | Aufgabe | aus Notebook |
|---|---|---|
| 1 | Daten verstehen (`str`, `summary`, NA-Check) | 02, 03 |
| 2 | Kennzahl berechnen (`Umsatz = Menge * Preis`) | 04 |
| 3 | Produktanalyse (`group_by` + `summarise`) | 04 |
| 4 | Regionalanalyse | 04 |
| 5 | Zeitliche Entwicklung | 05 |
| 6 | Visualisierung | 05 |
| 7 | Datenqualität prüfen | 03 |
| 8 | Fachliche Interpretation | alle |

## Der Kern des Projekts

```r
verkauf <- verkauf %>%
  mutate(Umsatz = Menge * Preis)

produktanalyse <- verkauf %>%
  group_by(Produkt) %>%
  summarise(Menge = sum(Menge), Umsatz = sum(Umsatz), .groups = "drop") %>%
  arrange(desc(Umsatz))
```

## Die eigentliche Prüfungsleistung

Der Code ist der einfache Teil. Bewertet wird die **Interpretation**.

Ein Beispiel aus dem Datensatz, das genau darauf zielt: Die **Tastatur**
bringt sehr wenig Umsatz, wird aber in der größten Stückzahl verkauft. Ist
sie deshalb unwichtig?

Die naive Antwort wäre "ja, streichen". Die analytische Antwort stellt
Gegenfragen:

- Ist die Tastatur ein **Zubehörartikel**, der zusammen mit Laptops verkauft
  wird? Dann würde ihr Wegfall auch Laptop-Verkäufe kosten.
- Ist sie ein **Einstiegsprodukt**, über das Neukunden kommen?
- Wie ist die **Marge**? Ein Produkt mit 50 € Preis und 40 € Marge kann
  profitabler sein als eines mit 900 € Preis und 50 € Marge. **Umsatz ist
  nicht Gewinn** -- und im Datensatz stehen keine Kosten.

Das ist der Unterschied zwischen einem Skript und einer Analyse.

## Zusätzliche Prüfungen im Notebook

```r
verkauf %>%
  group_by(Produkt) %>%
  summarise(Preise = n_distinct(Preis), Min = min(Preis), Max = max(Preis),
            .groups = "drop")
```

Diese Abfrage prüft, ob der Preis je Produkt konstant ist. Unterschiedliche
Preise für dasselbe Produkt können legitim sein (Rabatte, Preisänderung) --
oder ein Datenfehler. Beides muss man wissen, bevor man Summen bildet.

```r
table(verkauf$Region, verkauf$Produkt)   # Kreuztabelle
verkauf %>% mutate(Kumuliert = cumsum(Umsatz))  # laufende Summe
```

## Die Grenzen benennen

Zehn Datensätze aus zehn Tagen. Daraus lässt sich **keine** belastbare
Aussage über Regionen oder Produkte ableiten. Ein einziger Großauftrag
verschiebt die gesamte Rangfolge.

Diese Einordnung gehört in den Bericht. Sie ist kein Eingeständnis von
Schwäche, sondern Teil sauberer Arbeit.

\newpage

# Die wichtigsten Stolpersteine

Gesammelt beim Durchlaufen aller neun Notebooks -- das sind die Stellen, an
denen es tatsächlich klemmt.

## 1. NA frisst jede Berechnung

`mean(x)` gibt `NA` zurück, sobald ein einziger Wert fehlt. Ohne Warnung.
Lösung: `mean(x, na.rm = TRUE)`.

## 2. R zählt ab 1

`x[1]` ist das erste Element, nicht das zweite. Und `x[-1]` bedeutet
"alle außer dem ersten", nicht "das letzte" wie in Python.

## 3. Zuweisung mit `<-`, nicht `=`

`=` funktioniert, ist aber innerhalb von Funktionsaufrufen bereits als
Argumentzuweisung belegt.

## 4. geom_col() vs. geom_bar()

`geom_col()` zeichnet vorhandene Werte, `geom_bar()` zählt Vorkommen. Die
falsche Wahl erzeugt ein sinnloses Diagramm ohne Fehlermeldung.

## 5. summarise() meldet sich ungefragt

Ohne `.groups = "drop"` bleibt das Ergebnis gruppiert und dplyr gibt bei
jeder Ausführung eine Meldung aus.

## 6. install.packages() ohne CRAN-Spiegel

In einer frischen Umgebung: `trying to use CRAN without setting a mirror`.
Lösung: `options(repos = c(CRAN = "https://cloud.r-project.org"))`.

## 7. dbDisconnect() vergessen

Jede geöffnete Datenbankverbindung muss geschlossen werden.

## 8. Uneinheitliche Texte

`"Köln"`, `"koeln "` und `"KÖLN"` sind drei verschiedene Kategorien. Eine
Gruppierung liefert dann drei Zeilen statt einer -- und nichts sieht nach
einem Fehler aus.

## 9. Extrapolation

Ein Regressionsmodell gilt nur im Wertebereich der Daten, aus denen es
gebaut wurde.

\newpage

# Befehlsreferenz Python / R

## Grundlagen

| Aufgabe | Python | R |
|---|---|---|
| Zuweisung | `x = 5` | `x <- 5` |
| Datentyp prüfen | `type(x)` | `class(x)` |
| Umwandeln | `float("15")` | `as.numeric("15")` |
| Liste / Vektor | `[1, 2, 3]` | `c(1, 2, 3)` |
| Länge | `len(x)` | `length(x)` |
| Erstes Element | `x[0]` | `x[1]` |
| Fehlender Wert | `None` / `NaN` | `NA` |
| Wahrheitswerte | `True` / `False` | `TRUE` / `FALSE` |
| Paket laden | `import pandas as pd` | `library(dplyr)` |
| Paket installieren | `pip install pandas` | `install.packages("dplyr")` |

## Tabellen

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
| Sortieren | `df.sort_values("Umsatz")` | `arrange(df, Umsatz)` |
| Absteigend | `ascending=False` | `desc(Umsatz)` |
| Gruppieren | `df.groupby("Abt").sum()` | `group_by(Abt) %>% summarise(...)` |
| Häufigkeiten | `df["Abt"].value_counts()` | `count(df, Abt)` / `table()` |
| Dubletten weg | `df.drop_duplicates()` | `unique(df)` |
| Fehlende zählen | `df.isna().sum()` | `colSums(is.na(df))` |
| Zeilen mit NA weg | `df.dropna()` | `na.omit(df)` |
| CSV lesen | `pd.read_csv("x.csv")` | `read.csv("x.csv")` |
| CSV schreiben | `df.to_csv("x.csv", index=False)` | `write.csv(df, "x.csv", row.names = FALSE)` |

## Diagramme

| Diagramm | Seaborn | ggplot2 |
|---|---|---|
| Streudiagramm | `sns.scatterplot()` | `+ geom_point()` |
| Balken (Werte) | `sns.barplot()` | `+ geom_col()` |
| Balken (gezählt) | `sns.countplot()` | `+ geom_bar()` |
| Histogramm | `sns.histplot()` | `+ geom_histogram()` |
| Boxplot | `sns.boxplot()` | `+ geom_boxplot()` |
| Linie | `sns.lineplot()` | `+ geom_line()` |
| Titel / Achsen | `plt.title()` / `plt.xlabel()` | `+ labs(title=, x=, y=)` |
| Speichern | `plt.savefig()` | `ggsave()` |

## Datenbank

| Aufgabe | Python | R |
|---|---|---|
| Verbinden | `sqlite3.connect("x.db")` | `dbConnect(SQLite(), "x.db")` |
| Abfrage | `pd.read_sql_query(sql, con)` | `dbGetQuery(con, sql)` |
| Befehl ausführen | `cur.execute(sql)` | `dbExecute(con, sql)` |
| Tabellen auflisten | `sqlite_master` abfragen | `dbListTables(con)` |
| Schreiben | `df.to_sql("tab", con)` | `dbWriteTable(con, "tab", df)` |
| Schließen | `con.close()` | `dbDisconnect(con)` |

\newpage

# Was für die Prüfung zählt

## Die fünf Kernpunkte

**1. Der Workflow, nicht die Syntax.**
Prüfen → bereinigen → analysieren → visualisieren → **interpretieren**. Der
letzte Schritt ist der, der bewertet wird. Befehle kann man nachschlagen.

**2. `str()` und `summary()` als Reflex.**
Der Standard-Einstieg in jeden neuen Datensatz. Deckt Typfehler und
unmögliche Werte in Sekunden auf.

**3. Korrelation ist keine Kausalität.**
Bei jedem Zusammenhang die drei Alternativen prüfen: echte Ursache,
umgekehrte Wirkungsrichtung, dritte Größe.

**4. Mittelwert vs. Median.**
Bei Umsätzen, Gehältern und Bearbeitungszeiten ist der Median meist die
ehrlichere Kennzahl, weil er nicht auf Ausreißer reagiert.

**5. Grenzen benennen.**
Stichprobengröße, Zeitraum, fehlende Werte, Bereinigungsentscheidungen. Wer
die Grenzen der eigenen Analyse nennt, arbeitet sauber -- wer sie
verschweigt, wird bei der ersten Rückfrage unglaubwürdig.

## Typische Prüfungsfragen und die Antworten

**"Warum R und nicht Python?"**
R wurde als Statistiksprache entworfen, Statistik ist eingebaut statt
nachgerüstet. Python ist stärker, wenn die Analyse Teil eines größeren
Systems ist. Kein Entweder-oder.

**"Was ist der Unterschied zwischen `geom_col()` und `geom_bar()`?"**
`geom_col()` zeichnet vorhandene Werte, `geom_bar()` zählt Vorkommen.

**"Wann Median statt Mittelwert?"**
Wenn Ausreißer vorhanden oder zu erwarten sind, und bei schiefen
Verteilungen wie Umsatz, Gehalt, Bearbeitungszeit.

**"Warum nicht auf dem Produktivsystem auswerten?"**
Weil große Leseabfragen Tabellen blockieren und den operativen Betrieb
ausbremsen. Deshalb OLTP/OLAP-Trennung (Modul 18).

**"Was sagt R² aus?"**
Den Anteil der Streuung in der Zielgröße, der durch das Modell erklärt wird.
0,80 = 80 % erklärt, 20 % kommen von etwas anderem.

**"Was tun mit fehlenden Werten?"**
Es gibt keine technisch richtige Antwort -- die Entscheidung ist fachlich
und muss begründet und dokumentiert werden.

\newpage

# Kritische Einordnung des Materials

Zwei Punkte, die man kennen sollte:

## Die Datensätze sind sehr klein

Fünf bis zehn Zeilen. Didaktisch ist das sinnvoll -- man kann jedes
Zwischenergebnis von Hand nachrechnen. Es erzeugt aber eine falsche
Sicherheit:

- Eine Korrelation über acht Wertepaare ist **statistisch bedeutungslos**,
  auch wenn `cor()` eine schöne Zahl ausgibt.
- Ein Boxplot über sechs Werte zeigt keine belastbare Verteilung.
- Die Regression in Notebook 06 hat mehr Parameter-Unsicherheit als
  Aussagekraft.

Für den Lerneffekt ist das in Ordnung. In einer echten Auswertung wäre diese
Datenbasis nicht vertretbar.

## Umsatz ist nicht Gewinn

Das Abschlussprojekt fragt durchgehend nach Umsatz und leitet daraus
Handlungsempfehlungen ab. In der Realität entscheidet die **Marge**. Ein
Produkt mit hohem Umsatz und niedriger Marge kann weniger wert sein als
eines mit niedrigem Umsatz und hoher Marge.

Im Datensatz stehen keine Kosten -- also lässt sich die Frage nicht
beantworten. Genau das zu sagen, statt eine Empfehlung auf unvollständiger
Grundlage zu geben, ist die richtige analytische Reaktion.

\newpage

# Technisches und Quellen

## Umgebung

- Getestet mit **R 4.6.1**
- Pakete: `dplyr`, `ggplot2`, `readr`, `DBI`, `RSQLite`
- Jupyter-Kernel: **IRkernel** (Anzeigename "R")
- Alle Codebeispiele aus den neun Notebooks wurden ausgeführt und laufen
  fehlerfrei durch

## Ablage

Die Notebooks liegen als **Modul 19** im Repository `python-lernjourney`:

```
19_r-datenanalyse/
|-- README.md
|-- LERNBERICHT.md
|-- 00_Setup_und_Uebersicht_OL.ipynb      Einrichtung, zuerst ausfuehren
|-- 01_R_Grundlagen_LOESUNG.ipynb         \
|-- 02_Datenstrukturen_DataFrames_LOESUNG.ipynb
|-- 03_Datenimport_und_Bereinigung_LOESUNG.ipynb
|-- 04_dplyr_Datenanalyse_LOESUNG.ipynb    > alle Aufgaben ausgearbeitet
|-- 05_ggplot2_Visualisierung_LOESUNG.ipynb
|-- 06_Statistik_Korrelation_Regression_LOESUNG.ipynb
|-- 07_SQL_und_R_LOESUNG.ipynb
|-- 08_Aufgabe_DPA_LOESUNG.ipynb          /
`-- aufgabenblaetter/                     leere Schuelerversionen (_OL)
```

## Quellen

- Unterrichtsmaterial "R für Daten- und Prozessanalyse", Bildungsträger,
  24.08.2026
- Ergänzt um eigene Beispiele, Stolpersteine, Python-Übersetzungstabellen
  und kritische Einordnung

Original-Aufgabenblätter bleiben aus Urheberrechtsgründen lokal.
