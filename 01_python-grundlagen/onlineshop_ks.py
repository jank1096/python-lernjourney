def berechne_bestellung(artikel_preise, ist_vip_kunde):
    gesamtsumme = 0.0
    versandkosten = 4.99
    
    for preis in artikel_preise:
        if preis > 50.0:
            gesamtsumme += preis * 0.9
        else: 
            gesamtsumme += preis

    if ist_vip_kunde or gesamtsumme >= 100:
        versandkosten = 0.0
        
    endbetrag = gesamtsumme + versandkosten
    
    # --- Ausgabe ---
    print("--- Bestellübersicht ---")
    print("Warenwert:", round(gesamtsumme, 2), "€")
    print("Versand:  ", versandkosten, "€")
    print("Zu zahlen:", round(endbetrag, 2), "€")
    print("------------------------\n")


# === TESTLÄUFE ===

# Test 1: Normaler Kunde, ein teurer Artikel über 50€
warenkorb_1 = [19.99, 60.00, 5.50]
print("Erwartet: Warenwert ca. 79.49€, Versand 4.99€")
berechne_bestellung(warenkorb_1, False)

# Test 2: VIP-Kunde, kleine Bestellung
warenkorb_2 = [10.00, 15.00]
print("Erwartet: Warenwert 25.00€, Versand 0.0€")
berechne_bestellung(warenkorb_2, True)

# Test 3: Normaler Kunde, aber Warenwert über 100€
warenkorb_3 = [40.00, 40.00, 30.00]
print("Erwartet: Warenwert 110.00€, Versand 0.0€")
berechne_bestellung(warenkorb_3, False)
