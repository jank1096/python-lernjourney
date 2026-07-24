
# Datum: 14.04.2026
# Autor: Sagar Jalili



# 2. Die Collatz-Folge, die mit einer positiven Ganzzahl n beginnt, wird 
# erzeugt, indem man zwei einfache Regeln befolgt.TODO: Wenn n gerade ist, ist 
# die nächste Zahl in der Folge n/2. Wenn n ungerade ist, ist die nächste 
# Zahl in der Folge 3*n+1. Wenn wir den Prozess wiederholen, erzeugen 
# wir die Collatz-Folge, die auf Englisch hailstone sequence heißt. 
#FIXME: Schreibe eine rekursive Funktion hailstone(n), welche die Collatz-Folge 
#erzeugt, beginnend bei n. Höre auf, wenn die Sequenz die Zahl 1 erreicht (sonst 
# würden wir ewig in einem 1, 4, 2, 1, 4, 2, ... loop stecken bleiben) 
# Zum Beispiel, wenn n=5, sollte Dein Programm die folgende Folge 
# ausgeben: 
# 5 
# 16 
# 8 
# 4 
# 2 
# 1

def hailstone(n):

    if n == 1:
       print(int(n))
    elif n % 2 == 0:
        print(int(n))
        hailstone(n/2)  
        
    else:
        print(int(n))
        hailstone(3 * n + 1) 
        
hailstone(5)