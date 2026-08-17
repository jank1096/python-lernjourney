# 18 – Data Warehouse, Data Lake & ETL

Unterricht vom 17.08.2026. Erster Theorieblock zu Datenarchitektur: Wo liegen
Daten im Unternehmen, warum an mehreren Stellen, und wie kommen sie von A nach B.

Praxisteil: [`kundenverwaltung_etl.ipynb`](kundenverwaltung_etl.ipynb) – SQLite → Pandas → SQLite.

---

## Warum es diese Trennung überhaupt gibt

Der Ausgangspunkt ist kein Technik-Wunsch, sondern ein Konflikt:

**Eine Datenbank, die Bestellungen entgegennimmt, kann nicht gleichzeitig
gut Fünf-Jahres-Auswertungen rechnen.**

Rechnest du „Umsatz aller Filialen seit 2020" auf der Live-Datenbank, liest die
Abfrage Millionen Zeilen und blockiert dabei Tabellen. Die Kasse im Laden
hängt, der Kunde wartet. Also kopiert man die Daten regelmässig woanders hin
und rechnet dort. Aus diesem einen Konflikt folgt der Rest.

| Rolle | Fachbegriff | Optimiert auf |
|---|---|---|
| Livesystem, nimmt Vorgänge entgegen | **OLTP** – Online Transaction Processing | viele kleine Schreibvorgänge, `INSERT`/`UPDATE`/`DELETE` |
| Auswertungssystem | **OLAP** – Online Analytical Processing | wenige riesige Leseabfragen, Aggregation über Zeiträume |

---

## Die vier Speicherformen

| | Database | Data Warehouse | Data Mart | Data Lake |
|---|---|---|---|---|
| **Reichweite** | eine Anwendung | ganzes Unternehmen | eine Abteilung | ganzes Unternehmen |
| **Datentyp** | strukturiert | strukturiert (modern auch un-) | strukturiert | alles: struktur., semi-, unstrukturiert |
| **Struktur** | festes Schema | Schema on write | Schema on write (vom DWH geerbt) | Schema on read |
| **Zweck** | operativer Betrieb (OLTP) | BI, historische Analyse (OLAP) | eine Fachfunktion | Big Data, Exploration |

### Database
Die Kasse im Laden. Ein Vorgang, eine Zeile, sofort. Normalisiert, damit nichts
doppelt gespeichert wird. Kennst du aus [Modul 08](../08_datenbanken/).

### Data Warehouse (DWH)
Das Zentrallager. Zieht Daten aus allen operativen Systemen (ERP, CRM,
Webshop, Sensoren, externe Quellen) und **harmonisiert** sie: gleiche
Kundennummer, gleiches Datumsformat, gleiche Währung. Speichert aktuell **und
historisch**. Ist damit die „single source of truth" fürs Unternehmen.

Aufkommen: späte 1980er, damals rein für strukturierte Daten über Personen,
Produkte, Transaktionen. Moderne DWHs nehmen auch unstrukturiertes auf.

### Data Mart
Ausschnitt aus dem DWH für eine Abteilung. Marketing braucht keine Lohndaten.
Kleiner, schneller, einfacher zu berechtigen. Ein DWH hat oft mehrere Data Marts.
Nicht zwingend ein eigenes System, sondern eine abgegrenzte Teilmenge.

### Data Lake
Rohstofflager. Alles rein, wie es kommt: Logs, Videos, Mails, Sensorrohdaten,
Social-Media-Posts. Keine Struktur beim Reinlegen. Für Data Science, wenn man
noch nicht weiss, wonach man sucht.

**Data Swamp:** Ein Data Lake ohne Katalog und Metadaten. Daten sind drin,
aber keiner weiss was, woher, oder ob es stimmt. Der übliche Ausgang, wenn
niemand Verantwortung für die Datenpflege übernimmt.

**Enterprise Data Warehouse (EDW):** ein DWH, das wirklich das gesamte
Unternehmen bedient – die Abgrenzung gegen abteilungsweite Lösungen.

---

## Der wichtigste Einzelbegriff: Schema

| | Schema on write | Schema on read |
|---|---|---|
| Wann greift die Struktur? | beim **Schreiben** | beim **Lesen** |
| Passt ein Datensatz nicht? | wird abgelehnt | landet trotzdem drin |
| Wo? | Database, DWH, Data Mart | Data Lake |
| Vorteil | alles Gespeicherte ist sauber und sofort auswertbar | nichts geht verloren, schnell befüllt, flexibel |
| Nachteil | aufwändig, Änderungen am Schema sind teuer | Müll rein → Müll raus, Struktur muss jeder Leser selbst herstellen |

Wenn du dir aus dem ganzen Thema **einen** Satz merkst, dann diesen:
Schema on write kauft Qualität mit Aufwand, Schema on read kauft
Geschwindigkeit mit Unsicherheit.

---

## ETL und ELT

Wie kommen die Daten vom Quellsystem ins Ziel?

| | Reihenfolge | Transformation läuft | Typisch für |
|---|---|---|---|
| **ETL** | Extract → **Transform** → Load | unterwegs, auf einem eigenen Server | klassisches DWH |
| **ELT** | Extract → Load → **Transform** | im Zielsystem selbst | Data Lake, Cloud-DWH |

**ETL** war der Standard, solange Speicher teuer war: nur das laden, was man
wirklich braucht, und zwar schon im richtigen Format.

**ELT** kam mit billigem Cloud-Speicher und starken Zieldatenbanken: erst alles
roh reinkippen, Struktur später. Passt zu Schema on read.

Die Frage „wo transformiere ich?" ist nicht akademisch. Bei grossen Datenmengen
gewinnt fast immer das Zielsystem, weil es nur das **Ergebnis** überträgt statt
aller Rohzeilen. Genau das übt der Praxisteil an einem `GROUP BY` in SQL gegen
ein `groupby()` in Pandas.

---

## Die vier Komponenten eines Data Warehouse

1. **Zentrale Datenbank** – meist relational, on-premise oder Cloud. In-Memory-Datenbanken gewinnen, weil RAM billig geworden ist.
2. **Datenintegration** – die ETL-/ELT-Strecke: Abrufen, Bereinigen, Anreichern, Massenladen, Replikation.
3. **Metadaten** – Daten über die Daten. *Geschäftliche* Metadaten geben Kontext („was bedeutet Umsatz hier?"), *technische* beschreiben Ort und Struktur. Ohne Metadaten wird jedes Lager zum Swamp.
4. **Zugriffstools** – Abfrage- und Berichtstools, Data-Mining, OLAP-Tools, Dashboards.

## Die drei Schichten (klassische Architektur)

| Schicht | Was passiert | Womit |
|---|---|---|
| **Datenschicht** (unten) | Daten extrahieren, transformieren, laden; Metadaten entstehen | Datenbankserver, Data Marts, Data Lakes, ETL-Tools |
| **Semantische Schicht** (Mitte) | Daten für schnelle komplexe Abfragen umstrukturieren | OLAP-/OLTP-Server |
| **Analytische Schicht** (oben) | Anwender interagieren: Dashboards, Berichte, KPIs | Frontend-Clients, Sandbox für neue Datenmodelle |

---

## OLTP vs. OLAP im Detail

| | OLTP | OLAP |
|---|---|---|
| Datenorganisation | Zeilen und Spalten | **Cubes** (Würfel) |
| Eine Einheit ist | ein Datensatz (Kunde, Bestellung) | eine Zelle mit **aggregiertem** Wert |
| Dimensionen | – | z. B. Zeit × Produkt × Region |
| Optimiert für | schnelles Einfügen, Ändern, Löschen | schnelles Lesen und Aggregieren |
| Normalisierung | ja, Redundanz vermeiden | nein, bewusst denormalisiert für Tempo |

Ein Cube ist nur ein Denkmodell: statt „Zeile 4711" fragst du „Umsatz für
Produkt X, Region Nord, Q3". Drei Achsen, eine Zahl in der Zelle.

---

## Strukturiert vs. unstrukturiert

- **Strukturiert:** in ein festes Datenmodell überführt, in vordefinierte Felder abgebildet, per SQL lesbar. Musterbeispiel: relationale Tabelle.
- **Unstrukturiert:** Rohform, kein festes Modell. Social-Media-Posts, Chats, Satellitenbilder, IoT-Sensordaten, Mails, Präsentationen.
- **Semistrukturiert** (kam in der Quelle nur am Rand vor): hat Struktur, aber kein starres Schema. JSON, XML, Logzeilen.

Zahlen aus dem Oracle-Material zur Einordnung: rund 90 % aller Daten sind seit
2016 entstanden, etwa 95 % der Unternehmen haben mit unstrukturierten Daten zu
tun. Das erklärt, warum der Data Lake überhaupt erfunden wurde.

---

## Praxisteil

[`kundenverwaltung_etl.ipynb`](kundenverwaltung_etl.ipynb) baut den ETL-Zyklus
im Kleinen nach:

| Aufgabenteil | ETL-Schritt | Technik |
|---|---|---|
| 1 – Daten laden | Extract | `sqlite3.connect` + `pd.read_sql_query` |
| 2 – VIP-Spalte, Auswertung pro Land | Transform | boolesche Series, `groupby().agg()` |
| 3 – zurückschreiben, prüfen | Load | `df.to_sql`, Kontrolle über `sqlite_master` und `PRAGMA table_info` |
| Bonus | – | `str.endswith`, `sort_values` |

Die Quelltabelle `customers` bleibt unverändert, das Ergebnis landet in
`customers_vip` daneben. Kleine Version derselben Trennung wie OLTP/OLAP.

### Zwei Stolpersteine daraus

**Erst filtern, dann gruppieren verliert leere Gruppen.**
`df[df["vip"]].groupby("country").size()` lässt Austria komplett verschwinden,
weil dort niemand VIP ist. Für einen Bericht ist „Austria: 0" aber die
richtige Aussage. Deshalb besser über alle Zeilen aggregieren:
`groupby("country").agg(vip_anzahl=("vip", "sum"))`.

**SQLite kennt kein `BOOLEAN`.** Die Spalte `vip` kommt als `INTEGER` mit 0/1
zurück, nicht als `bool`. Wer nach dem Zurücklesen weiterrechnet, muss den Typ
kennen.

---

## Was für die Prüfung zählt

Kern für DPA: **OLTP vs. OLAP**, **Schema on write vs. on read**, **ETL vs.
ELT**, und die Begründung, warum Reporting nicht auf dem Produktivsystem läuft.
Data Lake und Data Mart meist nur zur Abgrenzung.

## Kritischer Hinweis zum Material

Die Unterrichtsfolien stammen inhaltlich von SAP, die Zusatz-PDFs von Oracle.
Beides sind **Hersteller-Marketingtexte**, keine neutralen Quellen – eines der
PDFs ist eine reine Wettbewerbsschrift gegen Snowflake. Die Definitionen darin
sind brauchbar, die Wertungen („X ist überlegen") gehören nicht in eine
Prüfungsantwort.

Auch die Vergleichsgrafik aus dem Unterricht hat eine Unschärfe: sie führt
„Predefined schema" (Database) und „Schema on write" (DWH) als Unterschied.
Praktisch ist das dasselbe Prinzip. Der echte Unterschied liegt in Reichweite
und Zweck, nicht im Schema-Zeitpunkt.

## Quellen

- Unterrichtsfoliensatz „Data Warehouse", Bildungsträger, Stand 29.01.2024 (Inhalte nach sap.com, talend.com, astera.com)
- Oracle: *What's the difference between a data lake, database, and a data warehouse?*
- Oracle: *Why are Data Lakes the Future of Big Data?* (Infografik)

Original-PDFs bleiben aus Urheberrechtsgründen lokal (`.gitignore`).
