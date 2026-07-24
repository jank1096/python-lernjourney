def transaktionen_hinzufuegen (konto, datum, beschreibung, betrag):
    neue_buchung = (datum, beschreibung, betrag)
    konto.append(neue_buchung)
    print(f" Gebucht: {beschreibung} ({betrag} €)") 


def finanz_report (konto):
    gesamte_einnahmen = 0.0
    gesamte_ausgaben = 0.0

    for transaktion in konto:
        betrag = transaktion [2]

        if betrag > 0 :
            gesamte_einnahmen= gesamte_einnahmen + betrag
        
        else:
            gesamte_ausgaben= gesamte_ausgaben + betrag

    kontostand = gesamte_einnahmen + gesamte_ausgaben
    
    print(f"Einnahmen gesamt: + {gesamte_einnahmen} €") 
    print(f"Ausgaben gesamt:  {gesamte_ausgaben} €") 
    print("---------------------") 
    print(f"Aktueller Kontostand: {kontostand} €\n") 

mein_girokonto = [ 
   ("01.10.2023", "Gehalt", 2500.00) 
] 
 
# 1. Wir buchen ein paar alltägliche Dinge 
transaktionen_hinzufuegen(mein_girokonto, "02.10.2023", "Miete", -850.00) 
transaktionen_hinzufuegen(mein_girokonto, "05.10.2023", "Supermarkt", -120.50) 
transaktionen_hinzufuegen(mein_girokonto, "10.10.2023", "Verkauf altes Handy", 150.00) 
transaktionen_hinzufuegen(mein_girokonto, "12.10.2023", "Kino", -15.00) 
 

finanz_report(mein_girokonto) 

mein_girokonto = [ 
   ("01.10.2023", "Gehalt", 2500.00) 
] 



