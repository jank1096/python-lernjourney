inventory = {
    "Apfel":   {"preis": 0.50, "bestand": 100},
    "Bananen": {"preis": 0.30, "bestand": 10},
    "Brot":    {"preis": 2.50, "bestand": 5}
}

premium_kunden = {"Lukas","Eva"}


#1 Funktion check_stock(limit)
def check_stock(limit):
    for produkt, daten in inventory.items():
        if daten["bestand"] < limit:
            print(f"Achtung: {produkt} muss nachbestellt werden! (Bestand: {daten['bestand']})")

#2 Funktion sell_item(name,menge)
def sell_item(name, menge, kunde=""): 
    if name not in inventory: 
        print(f"Fehler: {name} ist nicht im Inventar.")
        return
        
    produkt = inventory[name]

    if produkt ["bestand"] < menge:
        print(f"Fehler: nicht genug {name} auf Lager. (Bestand:{produkt['bestand']})")
        return
    
    produkt["bestand"] -= menge
    gesamt = produkt["preis"] * menge

#3 Logische Operatoren & Sets: 
    if kunde in premium_kunden:
        rabatt = gesamt * 0.10
        gesamt -= rabatt
        print(f"Premium-Rabatt für {kunde}: -{rabatt:.2f}€")
    
    print(f"Verkauf: {menge} x {name} - Gesamtpreis: {gesamt: .2f}€")

sell_item("Brot", 3, "Lukas")
check_stock(15)