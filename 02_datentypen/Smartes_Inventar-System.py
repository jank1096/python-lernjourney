# Das Smarte Inventar-System

# Dictionary um Inventar zu speichern.
# Keys sind Produktnamen.
# Values sind Dictionaries mit Preis und Bestand.

# Beispiel:
# # inventory = {
# "Apfel": {"preis": 0.50, "bestand": 100},
# "Bananen": {"preis": 0.30, "bestand": 10},
# "Brot": {"preis": 2.50, "bestand": 5

# # Deine Aufgaben

# 1. Funktion check_stock(limit):
# Schreibe eine Funktion, die das Inventar mit einem Loop durchläuft.
# Nutze ein If-Statement, um alle Produkte auszugeben, deren bestand kleiner als
# das limit ist.
# Gib eine Warnung aus: "ACHTUNG: [Produkt] muss nachbestellt werden!"

inventory = {
    "Apfel": {"preis": 0.50, "bestand": 100},
    "Bananen": {"preis": 0.30, "bestand": 10},
    "Brot": {"preis": 2.50, "bestand": 5},
    "Milch": {"preis": 1.20, "bestand": 2}
}

def check_stock(limit):
    print(f"===== Bestandsprüfung: Limit =====")
    for produkt,daten in inventory.items():
        if daten["bestand"] < limit:
            print(f"Achtung! {produkt} muss nachbestellt werden! (Aktueller Bestand: {daten['bestand']})")
    print("="*30)

# 2. Funktion sell_item(name, menge):
# Überprüfe mit in, ob das Produkt im Inventar existiert.
# Prüfe mit Vergleichsoperatoren, ob genug Bestand da ist.
# Wenn ja: Verringere den Bestand (Zuweisungsoperator -=) und gib den
# Gesamtpreis aus.
# Wenn nein: Gib eine Fehlermeldung aus.

# 3. Logische Operatoren & Sets:
# Erstelle ein Set mit "Premium-Kunden" (z. B. {"Lukas", "Eva"}).
# Wenn ein Kunde etwas kauft und im Set der Premium-Kunden ist, gib ihm 10%
# Rabatt auf den Preis.

# 4. String-Formatierung:
# Sorge dafür, dass alle Ausgaben (Rechnungen) sauber mit f-strings formatiert sind
# (z. B. Preise immer mit zwei Nachkommastellen).

# Das Inventar-Dictionary
inventory = {
    "Apfel": {"preis": 0.50, "bestand": 100},
    "Bananen": {"preis": 0.30, "bestand": 10},
    "Brot": {"preis": 2.50, "bestand": 5},
    "Milch": {"preis": 1.20, "bestand": 2}
}

premium_kunden = {"Lukas", "Eva"}

def check_stock(limit):
    print(f"===== Bestandsprüfung (Limit: {limit}) =====")
    for produkt, daten in inventory.items():
        if daten["bestand"] < limit:
            print(f"Achtung: {produkt} muss nachbestellt werden! (Aktueller Bestand: {daten['bestand']})")
    print("=" * 35)

def sell_item(kunde, name, menge):
    if name not in inventory:
        print(f"Fehler: Das Produkt '{name}' gibt es nicht im Sortiment.")
        return

    produkt_daten = inventory[name]
    
    if produkt_daten["bestand"] >= menge:
        produkt_daten["bestand"] -= menge
        
        gesamtpreis = menge * produkt_daten["preis"]
        
        if kunde in premium_kunden:
            rabatt = gesamtpreis * 0.10
            gesamtpreis -= rabatt
            status = "(Inkl. 10% Premium-Rabatt)"
        else:
            status = ""
        print(f"Rechnung für {kunde}:")
        print(f"{menge}x {name} verkauft.")
        print(f"Gesamtpreis: {gesamtpreis:.2f}€ {status}")
        print(f"Restbestand von {name}: {produkt_daten['bestand']}")
    else:
        print(f"Fehler: Nicht genügend Bestand von {name} vorhanden! (Nur noch {produkt_daten['bestand']} auf Lager)")
    print("=" * 35)


check_stock(8)

sell_item("Max", "Apfel", 5)
sell_item("Eva", "Brot", 2)
sell_item("Lukas", "Milch", 5)
sell_item("Tom", "Pizza", 1)