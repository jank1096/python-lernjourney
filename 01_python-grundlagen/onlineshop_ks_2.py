def berechne_bestellung(artikel_preise, ist_vip_kunde):
    gesamtsumme = 0.0
    versandkosten = 4.99
    
    # 1. FOR-Schleife: Gehe jeden Preis in der Liste durch
    for preis in artikel_preise:
        
        # 2. IF/ELSE: Prüfe, ob der Artikel teurer als 50€ ist
        if preis > 50.0:
            # Berechne den Preis minus 10% (Tipp: preis * 0.9)
            # und addiere ihn zur gesamtsumme (Tipp: += Operator)
            rabatt = preis*0.9
            gesamtsumme += rabatt
        else:
            # Addiere den normalen Preis zur gesamtsumme
            gesamtsumme += preis
    # 3. IF/ELSE für Versandkosten:
    # Prüfe, ob VIP-Kunde ODER gesamtsumme >= 100
    if ist_vip_kunde == True or gesamtsumme>=100:
        versandkosten = 0.0
    else:
        versandkosten = 4.99
        
    # 4. Endbetrag berechnen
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

#=======Output==============
# Erwartet: Warenwert ca. 79.49€, Versand 4.99€
# --- Bestellübersicht ---
# Warenwert: 79.49 €
# Versand:   4.99 €
# Zu zahlen: 84.48 €
# ------------------------

# Erwartet: Warenwert 25.00€, Versand 0.0€
# --- Bestellübersicht ---
# Warenwert: 25.0 €
# Versand:   0.0 €
# Zu zahlen: 25.0 €
# ------------------------

# Erwartet: Warenwert 110.00€, Versand 0.0€
# --- Bestellübersicht ---
# Warenwert: 110.0 €
# Versand:   0.0 €
# Zu zahlen: 110.0 €
# ------------------------