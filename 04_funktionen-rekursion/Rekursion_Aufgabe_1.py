# Rekursion 1

# 1.
def kapital(n):
    if n == 0:
        return 1000
    else:
        vorjahr = kapital(n - 1)
        return vorjahr + 0.05 * vorjahr

print(f"Nach 0 Jahren: {kapital(0)}€")
print(f"Nach 1 Jahr:  {kapital(1)}€")
print(f"Nach 5 Jahren: {kapital(5):.2f}€")

# 2.
def medikamentenmenge(n):
    if n == 0:
        return 5
    else:
        return 5 + medikamentenmenge(n - 1) * 0.60

for i in range(4):
    print(f"Tag {i}: {medikamentenmenge(i):.2f} mg")

# 3.
def flaecheninhalt(n, m):
    if n == 0:
        return m * m
    else:
        neue_seite = m / (2**n) 
        anzahl_neue = 3**n
        return flaecheninhalt(n - 1, m) + anzahl_neue * (neue_seite**2)

def umfang(n, m):
    if n == 0:
        return 4 * m
    else:
        neue_seite = m / (2**n)
        zuwachs = (3**n) * (3 * neue_seite) 
        abzug = (3**n) * neue_seite 
        return umfang(n - 1, m) + zuwachs - abzug

print(f"Fläche nach 2 Jahren: {flaecheninhalt(2, 10)} cm²")