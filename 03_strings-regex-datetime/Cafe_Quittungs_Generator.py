# 1. Variablen anlegen
kunde = "Lukas"
getraenk = "Cappuccino"
preis = 3.50

# 2. String-Manipulation
getraenk_gross = getraenk.upper()
name_laenge = len(kunde)

# 3. Ausgabe & Bonus
# .2f sorgt für 2 Nachkommastellen
print(f"===== Rechnung =====\nHey {kunde}, dein Getränk ist fertig!\nKunde: {kunde} ({name_laenge} Buchstaben)\nArtikel: {getraenk_gross}\nPreis: {preis:.2f} €\n" + "=" * 35)