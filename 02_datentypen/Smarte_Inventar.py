# CopyLeft 2026-04-08
# CC BY anonym Krull
# Author anonym Krull

# Dict. verwenden 
# Key = Produktnamen
# Values = dict = Preis / Bestand 

# check_tock(limit)- For schleife - if bestand klener als limit print() - Warning Nacbestellung

# sell_item(name, megne) 
# in produkt prüf.
# vergleichsoperator ob genug bestand 
# bestand verringern -- gesamtpreis ausgabe - if nein Fehler

# set mit premium kunden {"Lukas", "Eva"})
# if Kunde = Premium - 10 % rabatt gewähren 

# string formatiren = sauber formatieren zb. 2 nachkomma stellen.



inventory = { 
"Apfel": {"preis": 0.50, "bestand": 100}, 
"Bananen": {"preis": 0.30, "bestand": 10}, 
"Brot": {"preis": 2.50, "bestand": 5} }


def check_for_premium(kunde):
    return kunde in premium_kunden

def check_stock(limit):
    for produkt in inventory:
        if inventory[produkt]["bestand"] < limit:
            print(f"ACHTUNG: {produkt} muss nachbestellt werden!")

        
def sell_item(name, menge, kunde):
    if name not in inventory:
        print("Artikel nicht gefunden.")
        return

    if inventory[name]["bestand"] < menge:
        print("Nicht genügend Bestand.")
        return

    inventory[name]["bestand"] -= menge # Bestand - menge // -=
    gesamt = menge * inventory[name]["preis"]

    if check_for_premium(kunde):
        rabatt = gesamt * 0.10
        gesamt -= rabatt
        rabatt_text = "(mit dem 10% Premium-Rabatt)"
    else:
        rabatt_text = ""
    
    print("-"*30)
    print(f"""
        Verkauft: {menge}x {name}
         Preis: {gesamt:.2f}€ {rabatt_text}
         """)
    print("-"*30)
        
premium_kunden = {"anonym", "anonym", "Robin", "anonym"}

############## TEST #################
sell_item("Brot", 3, "anonym") 
check_stock(8)
sell_item("Bananen", 3, "Klaus") 