#Die Smarte Wetterstation
#Durchschnittstemperatur, Anzahl der Regentage
#Suche heissesten tag


# Funktion1
#Durchschnittstemparatur der ganzen Woche, Anzahl der Regen Tag
def wochen_bericht(wetterdaten):
    #Inisialise
    gesamte_temperatur = 0.0
    regentage = 0

    print("\n=== Wochenbericht ===")

    # Durch alle Tage gehen
    for tag in wetterdaten:
        temperatur = tag[1]
        niederschlag = tag[2]

        # Temperatur summieren
        gesamte_temperatur += temperatur

        # Prüfen, ob niederschlag > 0 , wenn ja addieren
        if niederschlag > 0.0:
            regentage += 1

    # Durchschnitt berechnen
    durchschnitt = gesamte_temperatur / len(wetterdaten)

    # Ausgabe
    print(f"Durchschnittstemperatur: {durchschnitt:.2f} °C")
    print(f"Anzahl der Regentage: {regentage}")


# Funktion2 
#Finde heissesten Tag

def suche_heissesten_tag(wetterdaten):
    max_temp = -100.0
    heissester_tag = ""

    print("\n=== Heissester Tag ===")
    # Durch alle Tage gehen
    for tag in wetterdaten:
        wochentag = tag[0]
        temperatur = tag[1]

        # Prüfen, ob diese Temperatur höher ist
        if temperatur > max_temp:
            max_temp = temperatur
            heissester_tag = wochentag

    # Ausgabe
    print(f"Der heißeste Tag war: {heissester_tag} mit {max_temp} °C")



#Testdaten erstellen
# Wochentag, Temperatur in Celsius °C, Niederschlag in mm

meine_woche = [
    ("Montag", 22.5, 0.0),
    ("Dienstag", 18.0, 5.2),
    ("Mittwoch", 23.0, 0.0),
    ("Donnerstag", 17.5, 5.0),
    ("Freitag", 24.0, 0.0),
    ("Samstag", 26.5, 0.0),
    ("Sonntag", 22.0, 1.2)
]
# Ausführung
wochen_bericht(meine_woche)
suche_heissesten_tag(meine_woche)

#Output
# === Wochenbericht ===
# Durchschnittstemperatur: 21.93 °C
# Anzahl der Regentage: 3

# === Heissester Tag ===
# Der heißeste Tag war: Samstag mit 26.5 °C