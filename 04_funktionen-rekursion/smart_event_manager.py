from datetime import datetime

blacklist = {"Unruhestifter Peter","Nörgler Nachbar" }
ticket_preise = (("VIP",150),("Standard",50))
events = {}

def add_guests(event_name, *gast_namen) -> list:
    """Fügt beliebig viele Gäste hinzu, soforn sie nicht auf der Blacklist stehen."""
    if event_name not in events:
        raise KeyError(f"Das Event'{event_name}' existiert nicht")

    hinzugefuegt = []
    try:
        for name in gast_namen:
            if name not in blacklist:
                events[event_name]["gaeste"].append(name)
                hinzugefuegt.append(name)
            else:
                print(f"WARNING: {name} staht auf der Blacklist und wurde ignoriert!")

    except Exception as e:
        print(f"Fehler aufgetreten: {e}")
    return hinzugefuegt

def add_event(name, datum_str):
    event_datum = datetime.strptime(datum_str,"%Y-%m-%d")
    events[name] = {"datum":event_datum, "gaeste":[]}
    print(f"Event '{name}' wurde für den {event_datum.strftime('%d.%m.%Y')} angelegt.")
        

print("--- Wilkommen im Smart-Event-Manager ---")

while True:

    print("\nOptionen: [1] Event erstellen, "
    "[2] Gäste hinzufügen, [3] Event anzeigen, [4] Gesamtkosten anzeigen, [0] Beenden")

    wahl = input("Wahl: ")

    try:
        if wahl == "1":
            name = input("Event-Name: ")
            datum_str = input("Datum (JJJJ-MM-TT): ")
            add_event(name,datum_str)
            
        elif wahl == "2":
            e_name = input("Zu welchem Event? ")
            g_input = input("Gäste (mit Komma getrennt): ")
            name_list = [n.strip() for n in g_input.split(",")]

            erfolg_liste = add_guests(e_name,*name_list)
            print(f"Erfolgreich hinzugefügt: {', '.join(erfolg_liste)}")
        
        elif wahl == "3":
            
            jetzt = datetime.now()
            zukuenftige = dict(filter(lambda item: item[1]["datum"] > jetzt , events.items() ))

            if not zukuenftige:
                print("Keine zukünftige Events geplant.")
            for n, daten in zukuenftige.items():

                d_formatiert = daten["datum"].strftime("%d.%m.%Y")
                print(f"- {n} ({d_formatiert}) | Gäste:{len(daten["gaeste"])}")

        elif wahl == "4":
            vip_preis = ticket_preise[0][1]
            standard_preis = ticket_preise[1][1]

            anzahl_vip = 7
            anzahl_standard = 26

            print(f"\nUmsatzvorschau bei {anzahl_vip} VIP-Tickets: {anzahl_vip * vip_preis}")
            print(f"\nUmsatzvorschau bei {anzahl_standard} Standard-Tickets: {anzahl_standard * standard_preis}")

        elif wahl == "0":
            print("Programm beendet. Auf Wiedersehen!")
            break
    except Exception as e:
        print(f" Ein unerwarteter Fehler ist aufgetreten: {e}")



# name_list = []
# e_name = input("Zu welchem Event? ")
# anzahl_gaeste = int(input("Wie viele Gäste zu disen Event gehören: "))
# for i in range(anzahl_gaeste):
#     g_input = input("Gäste (mit Komma getrennt): ")
#     g_kat = input("Hat der Gast einen VIP-Ticket (Ja/j, Nein/n) ?").lower()
#     gast = {}
#     gast["name"] = g_input
#     if g_kat == "ja" or g_kat == "j":
#         gast["vip"] = True
#     else:
#         gast["vip"] = False
    
#     name_list.append(gast)

# erfolg_liste = add_guests(e_name,*name_list)
# print(f"Erfolgreich hinzugefügt: {', '.join(erfolg_liste)}")

