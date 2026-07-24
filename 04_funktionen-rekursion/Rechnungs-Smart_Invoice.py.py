# Datum: 14.04.2026
# Author: Sagar Jalili


print("*"*50)
def erstelle_rechnung(rechnungs_id , kunde ,/, *posten, waehrung = "EURO", **optionen):
    summe=0
    for  preis in posten:
            summe += preis
    #return(summe)#Alles nach return wird nie ausgeführt
    for key, value in optionen.items():
        if key.lower() == "rabatt":
            summe = summe * (1- optionen[key])
        if key.lower() == "mwst":
            summe = summe * (1 + optionen[key])
    print(f"{rechnungs_id}, {kunde}:  Die Summe aller Deine Einkäufe ist: {summe:.2f} {waehrung}")

erstelle_rechnung(100, "Sarah", 50, 32, 72, Rabatt = 0.05, mwst = 0.02)
print("*"*50)