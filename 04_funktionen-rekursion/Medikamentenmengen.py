
# Datum: 14.04.2026
# Author: Sagar Jalili

# Ein Patient nimmt jeden Morgen 5 mg eines Medikaments ein. Im Laufe des Tages 
# werden von dem gesamten, im Körper befindlichen Medikament 40% abgebaut. Die 
# TODO:Funktion medikamentenmenge(n) beschreibe die Menge des Medikaments (in mg), die 
# sich am n-ten Tag morgens nach Einnahme des Medikaments im Körper befindet.  
# Ergänze die folgenden Problemreduktionsschritte und verallgemeinere sie zu einer 
# rekursiven Funktionsdefinition.  
# FIXME:
# medikamentenmenge(0)-> 5 mg 
# medikamentenmenge(1)-> 5 - 40% = 5 * 0.6 +5
# medikamentenmenge(2)-> (5 * 0.6 + 5)*0.6 + 5
# medikamentenmenge(3)-> ((5 * 0.6 + 5)*0.6 + 5)*0.6+5
# medikamentenmenge(4)-> (((5 * 0.6 + 5)*0.6 + 5)*0.6+5)*0.6+5
# medikamentenmenge(5)-> ((((5 * 0.6 + 5)*0.6 + 5)*0.6+5)*0.6+5)*0.6+5


def medikamentenmenge(n):
    if n == 0:
        return(5)
    else:
        menge = (medikamentenmenge(n - 1) * 0.6 + 5)
        return(menge)
    

ergebnis = (medikamentenmenge(4))
print(f"Die Menge des Medikaments im Körper am Tag 4 ist {ergebnis:.2f} mg. ")