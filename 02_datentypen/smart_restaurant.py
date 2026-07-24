def gericht_hinzufuegen(speisekarte, name, kategorie, preis):
    # 1. Erstelle ein Tupel aus den drei Werten
    neues_gericht = (name, kategorie, preis)
   
    # 2. Hänge das neue Tupel an die Liste 'speisekarte' an
    speisekarte.append(neues_gericht) 
   
    print(f"Neu auf der Karte: {name}")
 
def gerichte_filtern(speisekarte, wunsch_kategorie, max_preis): 
   print(f"\n--- Suche: {wunsch_kategorie} für maximal {max_preis} € ---") 
   
   # 1. Gehe mit einer for-Schleife durch alle Gerichte 
   for gericht in speisekarte: 
       
       # 2. Lies Name, Kategorie und Preis aus dem aktuellen Tupel aus 
       # (Tipp: Index 0 ist der Name, Index 1 die Kategorie, Index 2 der Preis) 
       name = gericht[0] 
       kategorie = gericht[1] 
       preis = gericht[2] # DEIN CODE HIER 
       
       # 3. Prüfe mit if/else, ob die Kategorie passt UND der Preis im Budget liegt 
       if kategorie == wunsch_kategorie and preis <= max_preis: # DEIN CODE HIER: 
           print(f"- {name}: {preis} €") 
 
 
# === TESTLÄUFE === 
 
# Unsere Hauptliste (die Speisekarte), die anfangs drei Gerichte enthält 
meine_speisekarte = [ 
   ("Cheeseburger", "Fleisch", 12.00), 
   ("Gemüsesuppe", "Vegan", 6.50), 
   ("Pizza Margherita", "Vegetarisch", 9.00) 
] 
 
# 1. Wir fügen zwei neue Gerichte hinzu 
gericht_hinzufuegen(meine_speisekarte, "Currywurst", "Fleisch", 7.50) 
gericht_hinzufuegen(meine_speisekarte, "Salat Mista", "Vegan", 5.00) 
 
# 2. Ein Kunde sucht vegane Gerichte bis 7.00 Euro 
gerichte_filtern(meine_speisekarte, "Vegan", 7.00) 
 
# 3. Ein anderer Kunde sucht Fleisch-Gerichte bis 10.00 Euro 
gerichte_filtern(meine_speisekarte, "Fleisch", 10.00) 