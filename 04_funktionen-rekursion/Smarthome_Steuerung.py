#14.04.2026
#Sagar Jalili
print("*"*100)
#Teil1: Die einfache Funktion (Ohne Parameter) 
def  system_status():
    print("System ist online. Alle Sensoren bereit.")
system_status()
#FÜR MICH: print(system_status()): Die Funktion gibt nichts zurück (None), 
# deshalb wird zusätzlich None ausgegeben.
#Teil 2: Funktion mit festen Parametern & Standardwerten
def  licht_einstellen(zimmer, helligkeit = 100):
    print(f"""Im {zimmer}\
 wurde das Licht auf {helligkeit} % gesetzt. """)
licht_einstellen("Wohnzimmer")

#Teil 3: Die Profi-Steuerung (*args und **kwargs)
def geraete_befehl(aktion, *geraete, **einstellungen):
    print(f"Aktion: {aktion} wird ausgeführt für: ")
    #print("Liste alle Geräte: ")
    for gereat in geraete:
        print(gereat)

    print("Einstellungen: ")
    for key, value in einstellungen.items():
        print(f"{key}: {value}")


#Test:
geraete_befehl("Einschalten",  "Fernseher", "Radio", Modus="Energiesparen" , Lautstaerke=10)
print("*"*100)