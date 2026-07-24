# 1. Testdaten erstellen
event_daten = {
    "Sommerfest": {"Anna", "Max", "Julia", "Lukas", "Tom"},
    "Halloween": {"Max", "Julia", "Sophie", "Tom", "Kevin"},
    "Silvester": {"Anna", "Lukas", "Sophie", "Kevin", "Lisa"}
}

# 2. Deine Mission: Die Funktionen

def stammgaeste_finden(events, party1, party2):
# Gäste die auf beiden Partys waren
    beide = events[party1] & events[party2]
    print(f"Stammgäste auf '{party1}' und '{party2}': {beide}")

def exklusive_gaeste(events, haupt_party, vergleichs_party):
# Gäste der Hauptparty
    nur_haupt = events[haupt_party] - events[vergleichs_party]
    print(f"Gäste, die nur auf der '{haupt_party}' waren (nicht auf '{vergleichs_party}'): {nur_haupt}")

def alle_einzigartigen_gaeste(events):
# Alle Gäste aller Partys
    sammel_set = set()
    
    for party in events:
        sammel_set.update(events[party])
    
    anzahl = len(sammel_set)
    print(f"Insgesamt waren {anzahl} verschiedene Personen im Club.")
    print(f"Alle Namen: {sammel_set}")

# 3. Ausführung
print("===== Club-Analyse Start =====")
stammgaeste_finden(event_daten, "Sommerfest", "Halloween")
exklusive_gaeste(event_daten, "Sommerfest", "Halloween")
alle_einzigartigen_gaeste(event_daten)
print("===== Analyse beendet =====")