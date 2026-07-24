# Restaurant Speisekarte (Name_des_Gerichts, Kategorie, Preis)
# BSP ("Spaghetti Napoli", "Vegetarisch", 9.50)
# 1 = gericht_hinzufügen funktion == Neuer Tupel
# 2 = gericht_filtern funktion == for zum durchegehen - index mit variable verknüpft
#     if bedingung gestellt == für kategorie oder kleiner gleich fpr Preis
#     else für fehlermedung wenn nichts passt

def gericht_hinzufuegen(Speisekarte, name, kategorie, preis):
    neues_gericht = (name, kategorie, preis)
    Speisekarte.append(neues_gericht)
    print(f"Neu auf der Karte: {name}")


def gericht_filtern(speisekarte, wunsch_kategorie, max_preis):
    print(f"\n--- Suche: {wunsch_kategorie} für maximal {max_preis} € ---")
    for gericht in speisekarte:
       
        name = gericht[0]
        kategorie = gericht[1]
        preis = gericht[2]

        if kategorie == wunsch_kategorie and preis <= max_preis:
            print(f"- {name}: {preis} €")

        # else: 
        #     print(f"Leider haben wir nichts was den Wünschen entspricht.")



            #TEST

meine_speisekarte = [
    ("Cheesebruger", "Fleisch", 12.00),
    ("Gemüsesuppe", "Vegan", 6.50),
    ("Pizza Margherita", "Vegetarisch", 9.00)
]            
print(meine_speisekarte)

gericht_hinzufuegen(meine_speisekarte, "Currywurst", "Fleisch", 7.50)
gericht_hinzufuegen(meine_speisekarte, " Salat Mista", "Vegan", 5.00)

gericht_filtern(meine_speisekarte, "Vegan", 7.00)


gericht_filtern(meine_speisekarte, "Fleisch", 10.00)

# gericht_filtern(meine_speisekarte, "Fleisch", 1.00)