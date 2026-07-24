def bestellung(artikel_preise, ist_vip_kunde):
    gesamtsumme = 0.0
    
    # 1. Teure Artikel rabattieren
    for preis in artikel_preise:
        if preis > 50.0:
            rabattierter_preis = preis * 0.90
            gesamtsumme = gesamtsumme + rabattierter_preis
        else:
            gesamtsumme = gesamtsumme + preis
            
    # 2. Versandkosten berechnen
    versandkosten = 4.99
    
    if ist_vip_kunde == True or gesamtsumme >= 100.0:
        versandkosten = 0.0
        
    # 3. Endbetrag berechnen
    endbetrag = gesamtsumme + versandkosten
    
    print("===== Bestellübersicht =====")
    print("Summe der Artikel:", round(gesamtsumme, 2), "Euro")
    print("Versandkosten:    ", round(versandkosten, 2), "Euro")
    print("=============================")
    print("Gesamtbetrag:     ", round(endbetrag, 2), "Euro")
    print()

bestellung([19.99, 60.00, 5.50], False)
bestellung([20.00, 30.00], True)