# 1. Testdaten erstellen (Liste mit 7 Tupeln)
meine_woche = [
    ("Montag", 22.5, 0.0),
    ("Dienstag", 18.0, 5.2),
    ("Mittwoch", 16.5, 12.0),
    ("Donnerstag", 20.0, 0.0),
    ("Freitag", 24.5, 0.0),
    ("Samstag", 26.0, 2.5),
    ("Sonntag", 21.0, 0.0)
]

#Wochenbericht
def wochenbericht(wetterdaten):
    summe_temperaturen = 0
    anzahl_regentage = 0
    

    for tag in wetterdaten:
        summe_temperaturen = summe_temperaturen + tag[1]

        if tag[2] > 0.0:
            anzahl_regentage = anzahl_regentage + 1
            

    durchschnitt = summe_temperaturen / 7
    
    print("Wochenbericht")
    print("Durchschnittstemperatur:", durchschnitt, "Grad")
    print("Regentage:", anzahl_regentage)

#Heissester
def suche_heissesten(wetterdaten):
    max_temp = 0
    name_heissester = ""
    
    for tag in wetterdaten:
        if tag[1] > max_temp:
            max_temp = tag[1]
            name_heissester = tag[0]
            
    print("\n Heissester Tag")
    print("Am waermsten war es am", name_heissester, "mit", max_temp, "Grad.")

wochenbericht(meine_woche)
suche_heissesten(meine_woche)