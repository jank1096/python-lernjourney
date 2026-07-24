# 1. Testdaten erstellen / Tupel
# "Tag", Temperatur, Niederschlag
meine_woche = [
    ("Montag", 18.5, 0.0),
    ("Dienstag", 22.0, 5.2),
    ("Mittwoch", 25.4, 0.0),
    ("Donnerstag", 28.1, 0.0),
    ("Freitag", 21.0, 12.5),
    ("Samstag", 19.5, 2.0),
    ("Sonntag", 17.0, 0.0)
]

# 2. Funktion 1
def wochen_bericht(wetterdaten):
    summe_temperatur = 0
    regentage = 0

# [0] = Name  
# [1] = Temperatur
# [2] = Regen
    for tag_daten in wetterdaten:
        summe_temperatur = summe_temperatur + tag_daten[1]
        
        if tag_daten[2] > 0.0:
            regentage = regentage + 1
            
    durchschnitt = summe_temperatur / 7
    
    print("===== Wochenbericht =====")
    print("Die Durchschnittstemperatur war " + str(round(durchschnitt, 2)) + "°C")
    print("Anzahl der Regentage: " + str(regentage))
    print("="*25)

# 3. Funktion 2
def suche_heissesten_tag(wetterdaten):
    max_temp = 0
    heissester_tag_name = ""
    
    for tag_daten in wetterdaten:
        aktuelle_temp = tag_daten[1]
        aktueller_name = tag_daten[0]
        
        if aktuelle_temp > max_temp:
            max_temp = aktuelle_temp
            heissester_tag_name = aktueller_name
            
    print("Der heißeste Tag war " + heissester_tag_name + " mit " + str(max_temp) + "°C.")

# 4. Ausführung
wochen_bericht(meine_woche)
suche_heissesten_tag(meine_woche)