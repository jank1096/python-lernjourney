def bestellung(artikel_preise, ist_vip_kunde):
    gesamtsumme = 0.0
    versandkosten = 4.99
    
    # 1. for-Schleife: Jeder Preis in der Liste
    for preis in artikel_preise:
        
        # 2. if/else: Prüfen ob teurer als 50€
        if preis > 50.0:
            gesamtsumme += preis * 0.9
        else:
            gesamtsumme += preis

    # 3. if/else für Versandkosten
    if ist_vip_kunde == True or gesamtsumme >= 100.0:
        versandkosten = 0.0
        
    # 4. Endbetrag
    endbetrag = gesamtsumme + versandkosten
    
    print("===== Bestellübersicht =====")
    print("Warenwert:", round(gesamtsumme, 2), "€")
    print("Versand:  ", versandkosten, "€")
    print("Gesamtpreis:", round(endbetrag, 2), "€")
    print("=" * 30)


# ===== Test =====

warenkorb_1 = [19.99, 60.00, 5.50]
print("Erwartet: Warenwert ca. 79.49€, Versand 4.99€")
bestellung(warenkorb_1, False)

warenkorb_2 = [10.00, 15.00]
print("Erwartet: Warenwert 25.00€, Versand 0.0€")
bestellung(warenkorb_2, True)

warenkorb_3 = [40.00, 40.00, 30.00]
print("Erwartet: Warenwert 110.00€, Versand 0.0€")
bestellung(warenkorb_3, False)