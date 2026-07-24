def gericht_hinzufuegen(speisekarte, name, kategorie, preis):
    #Neue Tupel aus den drei werten
    neues_gericht = (name, kategorie, preis)
    #Hängen an die Liste speisekarte an
    speisekarte.append(neues_gericht)
    print(f"Neu auf der Karte: {name}")

def gerichte_filtern(speisekarte, wunsch_kategorie, max_preis):
    print(f"\n--- Suche: {wunsch_kategorie} für maximal {max_preis} €--- ")

    for gericht in speisekarte:
        name = gericht[0] 
        kategorie = gericht[1]
        preis = gericht[2]

        if kategorie == wunsch_kategorie and preis <= max_preis:
            print(f"- {name}: {preis} €")
# === TESTLÄUFE === #
meine_speisekarte = [ ("Cheeseburger", "Fleisch", 12.00), 
                     ("Gemüsesuppe", "Vegan", 6.50), 
                     ("Pizza Margherita", "Vegetarisch", 9.00) ]
# 1. Wir fügen zwei neue Gerichte hinzu
gericht_hinzufuegen(meine_speisekarte, "Currywurst", "Fleisch", 7.50) 
gericht_hinzufuegen(meine_speisekarte, "Salat Mista", "Vegan", 5.00)
# 2. Ein Kunde sucht vegane Gerichte bis 7.00 Euro
gerichte_filtern(meine_speisekarte, "Vegan", 7.00)
#3. Ein anderer Kunde sucht Fleisch-Gerichte bis 10.00 Euro
gerichte_filtern(meine_speisekarte, "Fleisch", 10.00)





#output
# Neu auf der Karte: Currywurst
# Neu auf der Karte: Salat Mista

# --- Suche: Vegan für maximal 7.0 €--- 
# - Gemüsesuppe: 6.5 €
# - Salat Mista: 5.0 €

# --- Suche: Fleisch für maximal 10.0 €--- 
# - Currywurst: 7.5 €