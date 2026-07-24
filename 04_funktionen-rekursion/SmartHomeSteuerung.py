#Teil 1: Die einfache Funktion (Ohne Parameter)
def system_status():
    print("System ist online. Alle Sensoren bereit")

#Teil 2: Funktion mit festen Parametern & Standardwerten

def licht_einstellen(zimmer, helligkeit=100):
    print(f"Im {zimmer} wurde das Licht auf {helligkeit}% gesetzt.")

#Teil 3: Die Profi-Steuerung (*args und **kwargs)

def geraete_befehl(aktion, *geraete, **einstellungen):
    print(f"Aktion: {aktion} wird ausgeführt für:")

    # Geräte auflisten
    print("Geräte:")
    for i, geraet in enumerate(geraete, start=1):
        print(f"{i}. {geraet}")

    # Einstellungen auflisten
    print("Einstellungen:")
    for key, value in einstellungen.items():
        print(f"{key}: {value}")


# Test
system_status()
print("-"*60)
licht_einstellen("Wohnzimmer")
licht_einstellen("Küche", 70)
print("-"*60)
geraete_befehl("Einschalten","Fernseher", "Radio" ,Modus="Energiesparen", Lautstaerke=10)
geraete_befehl("Ausschalten","Fernseher", "Radio", "Handy" ,Modus="Energiesparen", Lautstaerke=0)
print("-"*60)

