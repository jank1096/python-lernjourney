meine_woche = [
    ("Montag", 22.5, 0.0), 
    ("Dienstag", 18.0, 5.2),
    ("Mittwoch", 17.0, 3.5),
    ("Donnerstag", 19.0, 2.2),
    ("Freitag", 23.0, 0.0),
    ("Samstag", 20.0, 1.0),
    ("Sonntag", 21.0, 0.0)
]

def  wochen_bericht(wetterdaten):
    summe_tempratur = 0.0
    regentage = 0

    for tag in wetterdaten:
        tempratur = tag[1]
        niederschlag = tag[2]
        
        summe_tempratur += tempratur

        if niederschlag > 0.0:
            regentage +=1
    durchschnitt = summe_tempratur/len(wetterdaten)

    print("----- Wochenbericht -----")
    print("Durchschnittstempratur: ", durchschnitt, "°C")
    print("Anzahl der Regentage: ", regentage)
    print("-"*20)

def suche_heissesten_tag(wetterdaten):
    max_temp = -100 # wetterdaten[0][1] # 22.5
    heissester_tag = "" # wetterdaten[0][0] # Montag

    for tag in wetterdaten:
        wochentag = tag[0]
        tempratur = tag[1]

        if tempratur > max_temp:
            max_temp = tempratur
            heissester_tag = wochentag
    print("----- Tempratur-record -----")
    print("Der heissester tag ist ", heissester_tag, "mit einen Tempratur von", max_temp, "°C")


wochen_bericht(meine_woche)
suche_heissesten_tag(meine_woche)