# CopyLeft 2026-04-07
# CC BY anonym Krull
# Author anonym Krull

# 1.  Kunden Namen = Variable setzen // String
#     Bestellte Getränk = Variable setzen // String
#     Preis = Variable festlegen // Float

#  2. Bestellte Getränke Upper = Nur Großbuchstaben

# 3.  f-String verwenden und ausgabe = "Hallo [Name], dein [Getränk] ist bereit!"

# 4. Umwandeln mit print()-Parameter zur Quittung
# ===============================
kunde =     "Klaus"
getränk =   "Latte Machiatto"
preis =     4.20
# ===============================

print(f"{kunde} ({len(kunde)} Buchstaben)")
print(getränk.upper())


# ===============================


print(f"Hallo {kunde}, dein {getränk.upper()} ist bereit!")

# ===============================

# ===============================


print(f"---Rechnung: Python Beans --- \n Kunde: \t{kunde}  ({len(kunde)} Buchstaben)\n Artikel: \t{getränk.upper()}\n Preis: \t{preis:.2f}\n-----------------------------")