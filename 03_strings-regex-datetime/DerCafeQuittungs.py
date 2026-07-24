# 1. Variablen
# kunden_Name = "Lukas"
# getraenk = "Cappuccino"
# preis = 3.5
#Input von User
kunden_Name = input("Namen des Kunden: ")
getraenk = input("Das bestellte getränk: ")
preis = float(input("Den Preis: "))
# 2. String-Manipulation
getraenk_gross = getraenk.upper()
name_laenge = len(kunden_Name)

# 3. Formatierte Ausgabe(f string)
print("------------------------------")

print(f"Hallo {kunden_Name}, dein {getraenk_gross} ist bereit!")



#print(f"""--- RECHNUNG: Python Beans ---\nKunde:\t{kunden_Name} ({name_laenge} Buchstaben)\nArtikel: {getraenk_gross}\nPreis:\t{preis:.2f} €\n------------------------------""")



print(f"""--- RECHNUNG: Python Beans ---
Kunde: {kunden_Name} ({name_laenge} Buchstaben)
Artikel: {getraenk_gross}
Preis: {preis:.2f} €
------------------------------""")