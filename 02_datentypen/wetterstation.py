# def wochen_bericht (daten, wochentag, temperatur, niederschlag):
#     daten = (wochentag, temperatur, niederschlag)
#     daten_woche.append(daten)
#     print(f" Am {wochentag} waren es {temperatur} Grad Celsius.") 



def wochen_bericht(wetterdaten):

    sum_temperatur = 0.0
    regentage = 0
    
    for daten in wetterdaten:
        temperatur = daten[1]
        niederschlag = daten[2]

        sum_temperatur += temperatur 

        if niederschlag > 0.0:
            regentage += 1

    durchschnittstemperatur = sum_temperatur/len(wetterdaten)

    print(f" Die Durchschnittstemperatur der Woche war: {durchschnittstemperatur} °C")


def suche_heissesten_tag(wetterdaten):
    max_temp = 0
    heissester_tag = ""
    
    for tag in wetterdaten:
        wochentag = tag[0]
        temperatur = tag[1]
        
        
        if temperatur > max_temp:
            max_temp = temperatur
            heissester_tag = wochentag
            
    print(f" Der heißeste Tag war mit {temperatur} °C der {wochentag}.")

            

            

meine_woche = [
                ("mo", 17.5, 1.00),("di", 20.3, 0.00), ("mi", 18.0, 8.25), 
                ("do", 22.3, 1.75), ("fr", 15.4, 12.25), ("sa", 19.0, 2.50), ("so", 25.00, 0.00)
                ]

wochen_bericht(meine_woche)

suche_heissesten_tag(meine_woche)