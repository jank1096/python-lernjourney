#Author: Sagar Jalili


Kunde = "Lukas" 
Artikel = "Cappuccino"
Preis = 3.5

Artikel = Artikel.upper()
print(f"Halo {Kunde}, dein {Artikel} ist bereit!")

print(f"--- RECHNUNG: Python Beans --- \nKunde:\t\t{Kunde} ({len(Kunde)} Buchstaben)\nArtikel:\t{Artikel}\nPreis:\t\t{Preis}€\n" + "-"*50)
