
#Author: Sagar JALILI

# Du hast eine eigene kleine Wetterstation im Garten stehen, die eine Woche lang Daten 
# gesammelt hat. Du möchtest diese Daten nun mit Python auswerten. 
# Die gemessenen Daten einer ganzen Woche solen in einer Liste gespeichert werden. 
# Jeder einzelne Tag wird als Tupel gespeichert, das genau drei Werte enthält: 
# (Wochentag, Temperatur_in_Celsius, Niederschlag_in_mm) 
# Ein einzelner Datensatz sieht also z.B. so aus: ("Montag", 22.5, 0.0) oder ("Dienstag", 18.0, 5.2). 
# Schreibe ein komplettes Python-Skript von Grund auf. Dein Programm sol folgendes tun: 
-------------------------------------------------------------------------------------------------------
#*****Der Code hat noch viele Fehler
--------------------------------------------------------------------------------------------------------
# Funktion 1: wochen_bericht(wetterdaten) 
# Schreibe eine Funktion, die die Liste übergeben bekommt und mit einer for-Schleife 
# durchgeht. Sie so l zwei Dinge berechnen und ausgeben: 
# ○ Die Durchschnittstemperatur der ganzen Woche (Tipp: Ale Temperaturen 
# addieren und am Ende durch die Anzahl der Tage, also 7, teilen). 
# ○ Die Anzahl der Regentage (Ein Regentag ist ein Tag, an dem der Niederschlag größer als 0.0 ist). 

def wochen_bericht(wetterdaten):
    i = 0
    j= 0
    sum = 0
   
    for tag in wetterdaten:
        wochentag = tag[0]
        temperatur = tag[1]
        niederschlag = tag[2]
        i = i + 1
        sum = sum + temperatur
        if niederschlag > 0.0:
            j = j+1
    average = sum / i
    print("Die Durchschnittstemperatur: ",average)
    print(" Die Anzahl der Regentage: ", j)

---------------------------------------------------------------------------------------------------------------------------------
# 3. Funktion 2: suche_heissesten_tag(wetterdaten) 
# Schreibe eine zweite Funktion, die ebenfa ls die Liste durchgeht. Sie so l herausfinden, an 
# welchem Wochentag es am wärmsten war und wie heiß es da war. 
# (Tipp für die Logik: Erste le vor der Schleife eine Variable wie max_temp = 0 und 
# überschreibe sie immer dann, wenn du in der Schleife eine Temperatur findest, die 
# größer ist als die bisherige max_temp).

def suche_heisesten_tag(wetterdaten, wochentag, temperatur, niederschlag):
    temperatur_list = []
    for tag in wetterdaten:
        tagesdaten = (wochentag, temperatur, niederschlag)
        temperatur = tagesdaten[1]
        temperatur_list.append(temperatur)
        heisestertag = max(temperatur_list)
        position = temperatur_list.index(max(temperatur_list))
        heissestertag = wetterdaten[position][0]
    print("Der heisseste Tag der Woche ist:", heissester_tag, "mit", heissester_temp, "°C")





--------------------------------------------------------------------------------------------------------------------------------------
#  Testdaten erstellen: 
# Erste le dir selbst eine Variable (z.B. meine_woche), die eine Liste mit 7 Tupeln (für 
# Montag bis Sonntag) enthält. Denke dir einfach realistische Werte für Temperatur und 
# Regen aus. 

meine_woche = [
    ("Montag", 12, 60),
    ("Dienstag", 14, 40),
    ("Mittwoch", 11, 70),
    ("Donnerstag", 15, 30),
    ("Freitag", 17, 20),
    ("Samstag", 16, 50),
    ("Sonntag", 13, 65)
]

wochen_bericht(meine_woche)
suche_heisesten_tag(meine_woche)1