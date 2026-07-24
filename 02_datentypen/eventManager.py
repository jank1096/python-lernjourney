event_daten = {"Sommerfest": {"Anna", "Max", "Julia", "Lukas", "Tom"},
"Halloween": {"Max", "Julia", "Sophie", "Tom", "Kevin"},
"Silvester": {"Anna", "Lukas", "Sophie", "Kevin", "Lisa"}}

def  stammgaeste_finden(events, party1, party2):
    auf2 = events[party1].intersection(events[party2])
    print(f"Diese Personen waren auf beiden Veranstaltungen: {auf2}.")

def exklusive_gaeste(events, haupt_party, vergleichs_party):
    diff = events[haupt_party].difference(events[vergleichs_party])
    print(f"Exklusive Gaeste waren:{diff}")

def  alle_einzigartigen_gaeste(events):
    gesammelt = set()                      #a.symmetric_difference(b)
    for party in events:
        gesammelt.update(events[party])
        anzahl= len(gesammelt)

    print(f"Insgesamt waren {anzahl} unterschiedliche Personen auf den Partys.")                                       
    print(gesammelt)



stammgaeste_finden(event_daten, "Halloween", "Silvester")
exklusive_gaeste(event_daten,"Sommerfest","Halloween")
alle_einzigartigen_gaeste(event_daten)

