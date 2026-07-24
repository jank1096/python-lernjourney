# CopyLeft 01.04.2026.
# CC BY anonym Krull
# Author anonym Krull



# Smart Shop
# Wird benötigt: Liste für Preise - "Vip" boolean zum bestätigen c
# For Schleife - PreisCheck - Rabatt c
# If - Else für Versand mit or c 
# Addition 

def berechne_bestellung(artikel_preise, ist_vip_kunde):
    gesamtsumme = 0
    for preis in artikel_preise:
        if preis > 50:
            rabattierter_preis = preis * 0.9 #den Preis rechne ich mal 0.9 weil mal 1 der Gesamtbetrag wäre
        else:
            rabattierter_preis = preis

        gesamtsumme += rabattierter_preis


    versandkosten = 4.99

    if ist_vip_kunde or gesamtsumme >= 100:
        versandkosten = 0.0


    rechnungsbetrag = gesamtsumme + versandkosten


    print(f"Zischensumme: {gesamtsumme:.2f} €")
    print(f"Versandkosten: {versandkosten:.2f} €")
    print(f"Rechnungsbetrag: {rechnungsbetrag:.2f}")     # 2 sind 2 nachkomma - f ist floating


# artikel_preise = [25,13,24.99]
# ist_vip_kunde = False

artikel_preise = [19.99,75,102.99]
ist_vip_kunde = True


berechne_bestellung(artikel_preise, ist_vip_kunde)