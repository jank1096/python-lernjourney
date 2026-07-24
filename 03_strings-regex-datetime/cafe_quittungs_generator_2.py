
# 1. Variablen anlegen
kunde = "Lukas"
getraenk = "Cappuccino"
preis = 3.50

# 2. String Manipulation
getraenk_gross = getraenk.upper()
laenge_name = len(kunde)

# 3. Formatierte Ausgabe
print(f"Hallo {kunde}, dein {getraenk_gross} ist bereit!")

# 4. Tabelle
print("\n--- RECHNUNG: Python Beans ---")
print(f"Kunde:      {kunde} ({laenge_name} Buchstaben)")
print(f"Artikel:    {getraenk_gross}")
print(f"Preis:      {preis:.2f} €")      # Bonus: 2 Nachkommastellen mit 2f 
print("------------------------------")