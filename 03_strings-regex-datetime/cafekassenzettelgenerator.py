# Variablen für Kunde und Bestellung
kunde = "Lukas"
getraenk = "Cappuccino"
preis = 3.50

#function
getraenk_gross = getraenk.upper()
name_laenge = len(kunde)


print(f"Hallo {kunde}, dein {getraenk_gross} ist bereit!")

# Beleg ausgeben
print("\nRECHNUNG: Café O'lé")
print(f"Kunde:\t\t{kunde} ({name_laenge} Buchstaben)")
print(f"Artikel:\t{getraenk_gross}")
print(f"Preis:\t\t{preis:.2f} €")