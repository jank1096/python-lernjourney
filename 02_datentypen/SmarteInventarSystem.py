inventory = { "Apfel": {"preis": 0.50, "bestand": 100}, 
             "Bananen": {"preis": 0.30, "bestand": 10}, 
             "Brot": {"preis": 2.50, "bestand": 5} }


# 1. Funktion: check stock

def check_stock(limit):
    for produkt in inventory:
        if inventory[produkt]["bestand"] < limit:
            print(f"ACHTUNG: {produkt} muss nachbestellt werden")


# Set mit Premium-Kunden
premium_kunden = {"Lukas", "Eva"}

def sell_item(name, menge, kunde):
    # Prüfen, ob Produkt existiert
    if name in inventory:
        # Prüfen, ob genug Bestand da ist
        if inventory[name]["bestand"] >= menge:
            # Gesamtpreis berechnen
            gesamtpreis = inventory[name]["preis"] * menge
            
            # Prüfen, ob Kunde Premium ist (logischer Operator)
            if kunde in premium_kunden:
                rabatt = gesamtpreis * 0.10
                gesamtpreis -= rabatt
                print(f"{kunde} ist Premium-Kunde 10% Rabatt angewendet.")
            
            # Bestand verringern
            inventory[name]["bestand"] -= menge
            
            print(f"{menge}x {name} verkauft an {kunde}. Gesamtpreis: {gesamtpreis:.2f} €")
        else:
            print("Nicht genug Bestand ")
    else:
        print("Produkt existiert nicht im Inventar")

# Test

check_stock(15)
sell_item("Brot", 3, "Lukas")  # mit Rabatt
sell_item("Apfel", 5, "Max")   # ohne Rabatt




