
def stammgaeste_finden(events, party1, party2):
    
    #Schnittmenge1 = events[party1].intersection(events[party2])
    Schnittmenge = events[party1] & events[party2]
    print("Personen auf beiden Partys: ",Schnittmenge)
    #print("Personen auf beiden Partys: ",Schnittmenge1)
            

def exklusive_gaeste(events, haupt_party, vergleichs_party):
    gaeste = events[haupt_party].difference(events[vergleichs_party]) #Left Join
    print("Exklusive gaeste: ",gaeste)



def alle_einzigartigen_gaeste(events):
    alle_gaeste = set()
    for gaeste in events.values():
        alle_gaeste = alle_gaeste.union(gaeste)
    
    print("Alle gaeste: ",alle_gaeste)
    print(f"Insgesamt Gäste: {len(alle_gaeste)}")
    #print(type(alle_gaeste))

#Testdaten
event_daten = {"Sommerfest": {"Anna","Max", "Julia", "Lukas", "Tom"},
               "Halloween": {"Max", "Julia", "Sophie", "Tom", "Kevin"},
               "Silvester": {"Anna", "Lukas", "Sophie", "Kevin", "Lisa"}
               }

stammgaeste_finden(event_daten,"Sommerfest","Silvester")
exklusive_gaeste(event_daten, "Halloween", "Silvester")
alle_einzigartigen_gaeste(event_daten)

