Speisekarte = ("Name des Gerichtes", "Kategorie", "Preis")

#1 Add Gericht 
def gericht_hinzufügen(Speisekarte,name,Kategorie,Preis):
    neues_gericht = (name, Kategorie, Preis)  

    print(f"Neu auf der Karte: {name}")

def gerichte_filtern(speisekarte, wunsch_kategorie, max_preis):
    print(f"\n--- Suche: {wunsch_kategorie} für maximal {max_preis} € ---")

    for gericht in speisekarte:

        name = gericht [0]
        Kategorie = [1]
        Preis = [2]

        if Kategorie == wunsch_kategorie and Preis <= max_preis:
            print(f"- {name}: {Preis} €")

# Startliste mit 3 Gerichten
meine_speisekarte = [
    ("Cheeseburger", "Fleisch", 12.00),
    ("Gemüsesuppe", "Vegan", 6.50),
    ("Pizza Margherita", "Vegetarisch", 9.00),
]

# 1. Zwei neue Gerichte hinzufügen
gericht_hinzufügen(meine_speisekarte, "Currywurst", "Fleisch", 7.50)
gericht_hinzufügen(meine_speisekarte, "Salat Mista", "Vegan", 5.00)

# 2. Kunde sucht vegane Gerichte bis 7.00 €
gerichte_filtern(meine_speisekarte, "Vegan", 7.00)

# 3. Kunde sucht Fleisch-Gerichte bis 10.00 €
gerichte_filtern(meine_speisekarte, "Fleisch", 10.00)