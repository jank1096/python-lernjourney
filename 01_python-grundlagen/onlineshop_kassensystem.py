def berechne_bestellung(artikel_preise, vip_kunde):
    gesamtpreis = 0.00
    versandkosten = 4.99 
    
    for preis in artikel_preise:
        
        if preis > 50:
            
            gesamtpreis += preis *0.9

        else:
            gesamtpreis += preis
    
        if vip_kunde == True or gesamtpreis >= 100:
            versandkosten = 0.0
        else:
            versandkosten = 4.99

    rechnungsbetrag = gesamtpreis + versandkosten


    print("--- Bestellübersicht ---")
    print("Warenwert:", round(gesamtpreis, 2), "€")
    print("Versand:  ", versandkosten, "€")
    print("Zu zahlen:", round(rechnungsbetrag, 2), "€")
    print("------------------------\n")



Warenkorb=[19.99, 60.00, 5.50, 27.00, 119.99,51.99]


berechne_bestellung(Warenkorb True)





