#1 Testdaten
meine_woche = [
    ("Montag",     22.5, 0.0),
    ("Dienstag",   18.0, 5.0),   
    ("Mittwoch",   15.3, 7.0),   
    ("Donnerstag", 20.1, 0.0),   
    ("Freitag",    27.8, 0.0),   
    ("Samstag",    24.5, 3.0),  
    ("Sonntag",    19.2, 0.0),   
]

#2
def wochen_bericht(wetterdaten):
    temp_summe = 0
    regen_tage = 0 

    for tag in wetterdaten:
        temp_summe = temp_summe + tag[1]

        if tag[2] > 0.0:
            regen_tage = regen_tage  + 1 

    durchschnitt = temp_summe / 7

    print("wochen_bericht")
    print(f"Durchschnitt: {durchschnitt:.1f} C")
    print(f"Regentage: {regen_tage}")

#3
def suche_heissesten_tag(wetterdaten):
    max_temp = 0 
    heißester_tag = ""

    for tag in wetterdaten:
        
        if tag[1] > max_temp:
            max_temp = tag[1]
            heißester_tag = tag[0]
    
    print(f"Heißerster Tag: {heißester_tag} mit {max_temp} C")

#4
print(wochen_bericht(meine_woche))
print()
print(suche_heissesten_tag(meine_woche))


