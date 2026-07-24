def transaktion_hinzufuegen(konto, datum, beschreibung, betrag): 
    # 1. Erstelle ein Tupel aus (datum, beschreibung, betrag) 
    neue_buchung = (datum, beschreibung, betrag)
# 2. Hänge das Tupel an die Liste 
    konto.append(neue_buchung)

    print(f"✅ Gebucht: {beschreibung} ({betrag} €)")

def finanz_report(konto): 
    gesamte_einnahmen = 0.0 
    gesamte_ausgaben = 0.0 
    print("\n=== FINANZ-REPORT ===") 
    # 1. Gehe jede Transaktion in der Liste durch
    for transaktion in konto: 
    # 2. Lies den Betrag aus dem Tupel aus (Index 2) 
        betrag = transaktion[2]
    # 3. Prüfe mit if/else: Ist der Betrag positiv oder negativ? 
        if betrag>0: 
            gesamte_einnahmen += betrag
    
    
        else: 
        # Addiere den (negativen) Betrag zu 'gesamte_ausgaben'
            gesamte_ausgaben += betrag
    
# 4. Berechne den finalen Kontostand (Einnahmen + Ausgaben) 
# Da die Ausgaben schon negativ sind, kannst du sie einfach addieren! 
    kontostand = gesamte_einnahmen + gesamte_ausgaben

# --- Ausgabe --- 
    print(f"Einnahmen gesamt: +{gesamte_einnahmen} €") 
    print(f"Ausgaben gesamt: {gesamte_ausgaben} €") 
    print("---------------------") 
    print(f"Aktueller Kontostand: {kontostand} €\n")


#=== TESTLÄUFE === # Unser Konto startet mit dem Gehalt 
mein_girokonto = [ ("01.10.2023", "Gehalt", 2500.00) ] 

# 1. Wir buchen ein paar alltägliche Dinge 
transaktion_hinzufuegen(mein_girokonto, "02.10.2023", "Miete", -850.00) 
transaktion_hinzufuegen(mein_girokonto, "05.10.2023", "Supermarkt", -120.50) 
transaktion_hinzufuegen(mein_girokonto, "10.10.2023", "Verkauf altes Handy", 150.00) 
transaktion_hinzufuegen(mein_girokonto, "12.10.2023", "Kino", -15.00)


# 2. Wir erstellen den Bericht am Ende des Monats 
finanz_report(mein_girokonto)


# ✅ Gebucht: Miete (-850.0 €)
# ✅ Gebucht: Supermarkt (-120.5 €)
# ✅ Gebucht: Verkauf altes Handy (150.0 €)
# ✅ Gebucht: Kino (-15.0 €)

# === FINANZ-REPORT ===
# Einnahmen gesamt: +2650.0 €
# Ausgaben gesamt: -985.5 €
# ---------------------
# Aktueller Kontostand: 1664.5 €