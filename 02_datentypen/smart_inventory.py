# Das Smarte Inventar-System

inventory = {
    "Apfel": {"preis": 0.50, "bestand": 100},
    "Bananen": {"preis": 0.30, "bestand": 10},
    "Brot": {"preis": 2.50, "bestand": 5}
}
premium_kunden = {"Lukas", "Eva"}

# 1. check_stock
def check_stock(limit):
    for produkt in inventory.values():
        if produkt["bestand"] < limit:
            print(f"ACHTUNG: {produkt} muss nachbestellt werden!")


# 2. sell_item
def sell_item(name, menge, kunde):
    if name not in inventory:
        print(f"Produkt nicht existent")
        return

    produkt = inventory[name]
    
    if produkt["bestand"] < menge:
        print(f"brauchen mehr {name} auf Lager! Nur {produkt['bestand']} verfügbar.")
        return

    preis = produkt["preis"]
    rabatt = ""

# 3. Logische Operatoren

    if kunde in premium_kunden:
        preis = preis * 0.9
        rabatt = " (10% Premium-Rabatt)"
    gesamtpreis = menge * preis

    produkt["bestand"] -= menge

    print(f"Verkauf: {menge}x {name} an {kunde}{rabatt}")
    print(f"Gesamtpreis: {gesamtpreis:.2f} €")
    print(f"Neuer Bestand von {name}: {produkt['bestand']}\n")

sell_item("Brot", 3, "Lukas")
check_stock(15)




sell_item("Brot", 3, "Lukas") # Lukas ist Premium -> Rabatt berechnen 
check_stock(15)               # Sollte Bananen und Brot auflisten 

 