# ============================================================
#  DER CAFÉ-QUITTUNGS-GENERATOR
# ============================================================


# ==========================
#  SCHRITT 1: VARIABLEN
# ==========================

# Hier legen wir die drei Grundvariablen an
kunde  = "Lukas"        # str  → Name des Kunden
getraenk = "Cappuccino" # str  → Name des Getränks
preis  = 3.50           # float → Preis in Euro


# ==========================
#  SCHRITT 2: STRING-MANIPULATION
# ==========================

# .upper() wandelt den kompletten String in GROSSBUCHSTABEN um
getraenk_gross = getraenk.upper()
print(getraenk_gross)   # → CAPPUCCINO

# len() zählt die Anzahl der Zeichen im String
name_laenge = len(kunde)
print(name_laenge)      # → 5


# ==========================
#  SCHRITT 3: F-STRING AUSGABE
# ==========================

# f-Strings: das f vor dem String erlaubt Variablen direkt mit {} einzubauen
print(f"Hallo {kunde}, dein {getraenk_gross} ist bereit!")
# → Hallo Lukas, dein CAPPUCCINO ist bereit!


# ==========================
#  SCHRITT 4: DIE QUITTUNG
# ==========================

# {preis:.2f} → zeigt den float immer mit genau 2 Nachkommastellen an
#               3.5 wird damit zu 3.50

print("--- RECHNUNG: Python Beans ---")
print(f"Kunde:{kunde} ({name_laenge} Buchstaben)")
print(f"Artikel:{getraenk_gross}")
print(f"Preis:{preis:.2f} €")
print("------------------------------")
