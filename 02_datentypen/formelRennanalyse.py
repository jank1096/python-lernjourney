
#Liste von Rundenzeiten

races = [
    {"ort": "Monaco", "zeiten": [75.2, 74.8, 76.1, 74.5, 82.0]},
    {"ort": "Spa", "zeiten": [104.2, 103.5, 105.0, 120.1]},
    {"ort": "Monza", "zeiten": [80.5, 79.8, 79.2, 81.0]}
]
#Berechne die Durchschnittszeit aller Runden
#Finde die beste Runde (Minimum) und die schlechteste Runde (Maximum).
def analysiere_rennen(rennen_dict):
    zeiten = rennen_dict["zeiten"]
    
    # Durchschnitt berechnen
    durchschnitt = sum(zeiten) / len(zeiten)
    
    # Beste und schlechteste Runde
    beste = min(zeiten)
    schlechteste = max(zeiten)
    abstand = schlechteste - beste 
    
    # print(f"Rennen in {rennen_dict['ort']}:")
    # print(f"Durchschnittszeit: {durchschnitt:.2f} Sekunden")
    # print(f"Beste Runde: {beste:.2f} Sekunden")
    # print(f"Schlechteste Runde: {schlechteste:.2f} Sekunden")
    # print(f"Abstand zwischen bester und schlechtester Runde = {abstand:.2f} Sekunden")

    print(f"""Rennen in {rennen_dict['ort']}:
    Durchschnittszeit: {durchschnitt:.2f} Sekunden
    Beste Runde: {beste:.2f} Sekunden
    Schlechteste Runde: {schlechteste:.2f} Sekunden
    Abstand zwischen bester und schlechtester Runde = {abstand:.2f} Sekunden""")
    
    
    
    for zeit in zeiten:
        # Check: mehr als 10% langsamer als Durchschnitt
        if zeit > durchschnitt + (durchschnitt * 0.10):  #durschnitt*1.10
            print(f" {zeit} BOXENSTOPP ODER FEHLER")
        
        
    
    print("-"*50)  
for rennen in races:
    analysiere_rennen(rennen)

def analysiere_orte(races):
    orte = set()
    
    for rennen in races:
        orte.add(rennen["ort"])
        
    
    anzahl = len(orte)
    
    print(f"Dieses Jahr haben wir an {anzahl} verschiedenen Orten trainiert.")
    print(f"Orte: {orte}")
    
analysiere_orte(races)
