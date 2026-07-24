# jahr 0 besteht aus dem BasisQ
# jedes jahr wachsen an neue Q an 3Q seiten

# n Jahren
# m  Grund seite des BasisQ

# n = 0 -> m - umfagne 4m

def umfang(n, m): # (2, 6cm)
    if n == 0:
        return 4 * m # (4*6 = 24)
    else:
        anzahal_neue = 3 ** n # 3^2 = 9
        seitenlaenge_neu = m /(3**n) # 6/3^2 = 0.333
        zuwachs = anzahal_neue * 2 * seitenlaenge_neu # 9 * 2 * 0.333 = 18
        return umfang(n-1, m) + zuwachs 

# 4 -1-1 = 2 -> Delta U

def flaescheninhalt(n,m):
    
    if n == 0:
        return m**2
    else:
        anzahal_neue = 3 ** n # 3^2 = 9
        flaesche_neu = (m / ((3**n)) ) **2
        return flaescheninhalt(n-1,m) + anzahal_neue * flaesche_neu
    
print(umfang(2,6))
print(flaescheninhalt(2,6))

