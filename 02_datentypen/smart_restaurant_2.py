

#Copyleft: 01.04.2026
#license:
#Author: Sagar Jalili


def gericht_hinzufuegen(speisekarte, name, kategorie, preis):
    neues_gericht = (name, kategorie, preis)
    speisekarte.append(neues_gericht)
    print(f"neu auf die Karte: {name}")

def gerichte_filtern(speisekarte, wunsch_kategorie, max_preis):
    print(f"\n--- Suche: {wunsch_kategorie} für maximal {max_preis} € ---") 
    for gericht in speisekarte:
        name = gericht[0]
        kategorie = gericht[1]
        preis = gericht[2]
        if wunsch_kategorie == kategorie and max_preis >= preis:
          print(f"- {name}: {preis} €") 
          break
    else: 
         print("Ich habe keine passende Gericht gefunden.")


meine_speisekarte = [ 
   ("Cheeseburger", "Fleisch", 12.00), 
   ("Gemüsesuppe", "Vegan", 6.50), 
   ("Pizza Margherita", "Vegetarisch", 9.00)]

gericht_hinzufuegen(meine_speisekarte, "Currywurst", "Fleisch", 7.50) 
gericht_hinzufuegen(meine_speisekarte, "Salat Mista", "Vegan", 5.00)

gerichte_filtern(meine_speisekarte, "Fleisch", 10.00) 
    

