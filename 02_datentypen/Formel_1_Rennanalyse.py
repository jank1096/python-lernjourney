# Rennanalyse-Tool Datenstruktur

# Wir nutzen eine Liste von Dictionaries, wobei jedes Dictionary ein Rennen repräsentiert:
# races = [
# {"ort": "Monaco", "zeiten": [75.2, 74.8, 76.1, 74.5, 82.0]},
# {"ort": "Spa", "zeiten": [104.2, 103.5, 105.0, 120.1]},
# {"ort": "Monza", "zeiten": [80.5, 79.8, 79.2, 81.0]}
# ]

# 1. Funktion analysiere_rennen(rennen_dict):
# Ein Dictionary erstellen
# Durchschnittszeit aller Runden (Summe der Zeiten, Anzahl der Runden)
# Beste Runde finden (Minimum)
# F-String um die Zusammenfassung printen

# 2. Ausreißer Check (Logik & Vergleich)
# In Monaco eine Zeit von 82.0sec (Vllt. ein Boxenstopp)
# Funktion erweitern: Wenn Runde 10% langsamer ist als der Durchschnitt -> Ausgabe: Fehler/Boxenstopp

# 3. Globales Ranking (Sets & Loops)
# Funktion die alle Orte extrahiert an denen gefahren wurde und es als Set ausgibt
# Anzeige: Dieses Jahr haben wir an {anzahl} verschiedenen Orten trainiert.

# 4. Mathematische Operatoren
# Abstand zwischen  der besten und schlechtesten Runde in jedem Rennen berechnen

# Beispiel: 
#  --- ANALYSE: MONACO ---
# Durchschnitt: 76.52s
# Beste Runde: 74.50s
# Sollte nachgebessert werden: Runde 5 (82.0s) - BOXENSTOPP ODER FEHLER
# Differenz Best/Worst: 7.50s
# -----------------------

races = [
    {"ort": "Monaco", "zeiten": [75.2, 74.8, 76.1, 74.5, 82.0]},
    {"ort": "Spa", "zeiten": [104.2, 103.5, 105.0, 120.1]},
    {"ort": "Monza", "zeiten": [80.5, 79.8, 79.2, 81.0]}
]

def analysiere_rennen(rennen_dict):
    ort = rennen_dict["ort"]
    zeiten = rennen_dict["zeiten"]
    
    durchschnitt = sum(zeiten) / len(zeiten)
    beste = min(zeiten)
    schlechteste = max(zeiten)
    differenz = schlechteste - beste
    
    print(f"=============== Analyse: {ort} ===============")
    print(f"=> Durchschnitt: {durchschnitt:.2f}s")
    print(f"=> Beste Runde: {beste:.2f}s")
    
    schwellenwert = durchschnitt * 1.1
    
    for i, runde in enumerate(zeiten, 1):
        if runde > schwellenwert:
            print(f"Könnte besser sein: Runde {i} ({runde:.1f}s) -> Fehler oder Boxenstopp")
            
    print(f"=> Differenz Beste - Schlechteste: {differenz:.2f}s")
    print("=" * 46)

def extrahiere_orte(renn_liste):
    orte_set = {rennen["ort"] for rennen in renn_liste}
    return orte_set


for rennen in races:
    analysiere_rennen(rennen)

besuchte_orte = extrahiere_orte(races)
print(f"\n===> Dieses Jahr haben wir an {len(besuchte_orte)} verschiedenen Orten trainiert <===")

# Durchschnitt & Extremwerte: Die Funktionen sum(), len(), min() und max() sind hier der effizienteste Weg.
# Mit :.2f im f-string runden wir die Ausgabe auf zwei Nachkommastellen für eine saubere Optik.
# Die 10%-Logik: Ein Boxenstopp wird erkannt, wenn Zeit>Durchschnitt×1,1.
# In Monaco ist der Durchschnitt 76,52s.
# Der Schwellenwert liegt also bei 84,17s.
# Hinweis: Die 82.0s in Monaco liegen tatsächlich knapp unter der 10%-Grenze zum Gesamtdurchschnitt (76,52×1,1=84,17).
# In Spa hingegen wird die Runde mit 120,1s korrekt als Fehler markiert, da sie deutlich über dem Durchschnitt liegt.
# Sets: Das Set {rennen["ort"] for rennen in renn_liste} sorgt automatisch dafür,
# dass jeder Ort nur einmal gezählt wird, selbst wenn "Monaco" dreimal in der Liste stünde.
# Differenz: Dies zeigt die Spanne (Range) der Performance innerhalb eines Rennens auf.