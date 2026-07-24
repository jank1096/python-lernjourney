def kapital(n):
    if n == 0:              # Basisfall
        return 1000
    else:                   # Rekursive
        return kapital(n - 1) * 1.05

print(kapital(5))
print('-'*60)

def medikamentenmenge(n):
    if n == 0:
        return 0
    else:
        return 0.6 * medikamentenmenge(n - 1) + 5
print(medikamentenmenge(5))
print('-'*60)


def umfang(n, m):
    if n == 0:
        return 4 * m
    else:
        return 4 * m + 3 * umfang(n - 1, m / 3)
    

print(umfang(1,10))
print('-'*60)


def flaecheninhalt(n, m):
    if n == 0:
        return m ** 2
    else:
        return m ** 2 + 3 * flaecheninhalt(n - 1, m / 3)

print(flaecheninhalt(1,10))
print('-'*60)


