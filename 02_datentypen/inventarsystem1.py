#CopyLeft: 09.04.2026
#License:
#Author:  Sagar Jalili

# Premium-Kunden
premium_kunde = {"Lukas", "Eva"}

# Inventar
inventory = {
    "Apfel": {"preis": 0.50, "bestand": 100},
    "Bananen": {"preis": 0.30, "bestand": 10},
    "Brot": {"preis": 2.50, "bestand": 5}
}


# 1. Bestand prüfen
def check_stock(limit):
    for produkt, infos in inventory.items():
        if infos["bestand"] < limit:
            print(f"ACHTUNG: {produkt} muss nachbestellt werden!")


# 2. Artikel verkaufen
def sell_item(name, menge, kunde):

    # Existiert Produkt
    if name not in inventory:
        print("Fehler: Produkt nicht gefunden!")
        return

    # Genug Bestand
    if inventory[name]["bestand"] < menge:
        print("Fehler: Nicht genug auf Lager!")
        return

    # Preis berechnen
    preis = inventory[name]["preis"] * menge

    # Rabatt für Premium
    if kunde in premium_kunde:
        preis = preis - preis * 0.1

    # Bestand reduzieren
    inventory[name]["bestand"] -= menge

    # Ausgabe
    print(f"--- RECHNUNG ---")
    print(f"Kunde:   {kunde}")
    print(f"Produkt: {name}")
    print(f"Menge:   {menge}")
    print(f"Preis:   {preis:.2f} €\n")


# Beispiel
sell_item("Brot", 3, "Lukas")
check_stock(15)