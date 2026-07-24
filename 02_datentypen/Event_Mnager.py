#Copyleft: 06.04.2026
#Linsence:
#Author: Sagar Jalili


event_daten = {
    "Sommerfest": {"Anna", "Max", "Julia", "Lukas", "Tom"},
    "Halloween": {"Max", "Julia", "Sophie", "Tom", "Kevin"} ,
    "Silvester": {"Anna", "Lukas", "Sophie", "Kevin", "Lisa"}
}
print(event_daten);

def stammgaeste_finden(events, party1, party2): 
    for person in events[party1]:
        if person in events[party2]:
            print(person)


def  exklusive_gaeste(events, haupt_party, vergleichs_party) :
    for person in events[haupt_party]:
        if person not in events[vergleichs_party]:
            print(person)


def alle_einzigartigen_gaeste(events) :
    Sammel_Set= set()
    for gaeste in events.values():
        for person in gaeste:
            Sammel_Set.add(person)
    anzahl = len(Sammel_Set)
    print("Anzahl der Gaeste: ", anzahl)
    print("alle Gaeste sind: ", Sammel_Set)




#Testen
stammgaeste_finden(event_daten, "Sommerfest", "Halloween")
print("-"*100)

exklusive_gaeste(event_daten, "Sommerfest", "Halloween")
print("-"*100)
alle_einzigartigen_gaeste(event_daten)