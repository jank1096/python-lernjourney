def finde_stammgaeste(daten, p1, p2):
    beidseitig = daten[p1].intersection(daten[p2])
    print("Personen auf beiden Partys:", beidseitig)

def exklusive_besucher(daten, ziel_party, vergleich):
    exklusiv = daten[ziel_party] - daten[vergleich]
    print("Exklusive Gäste:", exklusiv)

def alle_besucher_erfassen(daten):
    gesamtliste = set()
    for besucher in daten.values():
        gesamtliste.update(besucher)
    
    print("Alle Gäste:", gesamtliste)
    print(f"Insgesamt Gäste: {len(gesamtliste)}")

# Datensatz
event_daten = {
    "Sommerfest": {"Anna", "Max", "Julia", "Lukas", "Tom"},
    "Halloween": {"Max", "Julia", "Sophie", "Tom", "Kevin"},
    "Silvester": {"Anna", "Lukas", "Sophie", "Kevin", "Lisa"}
}

# Ausführung
finde_stammgaeste(event_daten, "Sommerfest", "Silvester")
exklusive_besucher(event_daten, "Halloween", "Silvester")
alle_besucher_erfassen(event_daten)