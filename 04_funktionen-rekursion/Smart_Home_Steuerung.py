# Smart Home Steuerung

# 1.
def system_status():
    print("System ist online. Alle Sensoren bereit.")

system_status()

# 2.
def licht_einstellen(zimmer, helligkeit=100):
    print(f"Im Zimmer {zimmer} wurde das Licht auf {helligkeit}% gesetzt.")

licht_einstellen("Wohnzimmer", 50)
licht_einstellen("Küche")

# 3.
def geraete_befehl(aktion, *geraete, **einstellungen):
    print(f"Aktion => {aktion} wird ausgeführt für:")
    
    for geraet in geraete:
        print(f" => Gerät: {geraet}")
    
    if einstellungen:
        print("Zusatz-Einstellungen:")
        for schluessel, wert in einstellungen.items():
            print(f" => {schluessel}: {wert}")

geraete_befehl("Einschalten", "Fernseher", "Radio", "Lampe", Modus="Energiesparen", Lautstaerke=10)