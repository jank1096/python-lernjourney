#Datum: 14.04.2026
#Author: Sagar Jalili

# Aufgabe 1: Rekursive Zinseszins-Rechnung 
# TODO:Ein Kapital von 1000 Euro wird jährlich mit 5% verzinst. Die 
# Funktion kapital(n) beschreibe den Kapitalwert nach n Jahren.  
# FIXME:kapital(0) ->  
#       1000 
# kapital(5) -> 
#       kapital(4) + 0.05 * kapital(4)

def kapital(n, kapital_0):
    if n == 0:
        return(kapital_0)
    else:
        return(kapital(n - 1, kapital_0) + kapital(n - 1, kapital_0) *0.05)
    
print(kapital(5, 1000))