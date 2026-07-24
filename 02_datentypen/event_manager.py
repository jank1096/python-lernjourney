# ============================================================
#  DER SMARTE EVENT-MANAGER
#  Themen: Dictionary, Set, Schnittmenge, Differenz, Vereinigung
# ============================================================


# ==========================
#  SCHRITT 1: TESTDATEN
# ==========================

# Ein Dictionary speichert Daten als Key:Value Paare
# Key   = Name der Party (String)
# Value = Gästeliste (Set)
#
# Sets erkennst du an {} OHNE Doppelpunkt
# Dictionaries erkennst du an {} MIT Doppelpunkt (:)

event_daten = {
    "Sommerfest": {"Anna", "Max", "Julia", "Lukas", "Tom"},
    "Halloween":  {"Max", "Julia", "Sophie", "Tom", "Kevin"},
    "Silvester":  {"Anna", "Lukas", "Sophie", "Kevin", "Lisa"}
}


# ==========================
#  FUNKTION 1: STAMMGÄSTE
# ==========================

# Diese Funktion findet Personen, die auf BEIDEN Partys waren
# → das nennt man Schnittmenge → Symbol: &

def stammgaeste_finden(events, party1, party2):
    # events["Sommerfest"] gibt uns das Set der Sommerfest-Gäste zurück
    gaeste_party1 = events[party1]
    gaeste_party2 = events[party2]

    # & = Schnittmenge → nur wer in BEIDEN Sets vorkommt
    stammgaeste = gaeste_party1 & gaeste_party2

    print(f"Stammgäste ({party1} & {party2}):", stammgaeste)


# ==========================
#  FUNKTION 2: EXKLUSIVE GÄSTE
# ==========================

# Diese Funktion findet Personen, die auf der Hauptparty waren
# aber NICHT auf der Vergleichsparty
# → das nennt man Differenz → Symbol: -

def exklusive_gaeste(events, haupt_party, vergleichs_party):
    gaeste_haupt      = events[haupt_party]
    gaeste_vergleich  = events[vergleichs_party]

    # - = Differenz → wer ist in haupt aber NICHT in vergleich?
    nur_haupt = gaeste_haupt - gaeste_vergleich

    print(f"Nur auf '{haupt_party}', nicht auf '{vergleichs_party}':", nur_haupt)


# ==========================
#  FUNKTION 3: ALLE GÄSTE
# ==========================

# Diese Funktion sammelt ALLE Gäste aus ALLEN Partys zusammen
# → das nennt man Vereinigung → Symbol: |

def alle_einzigartigen_gaeste(events):
    # Wir starten mit einem leeren Set als "Sammel-Topf"
    alle_gaeste = set()

    # for-Schleife: gehe jede Party im Dictionary durch
    # .values() gibt uns nur die Sets (also die Gästelisten) zurück
    for gaeste in events.values():
        # | = Vereinigung → füge alle Gäste aus diesem Set hinzu
        alle_gaeste = alle_gaeste | gaeste

    # len() zählt wie viele Elemente im Set sind
    print("Anzahl einzigartiger Gäste:", len(alle_gaeste))
    print("Alle Gäste:", alle_gaeste)


# ==========================
#  SCHRITT 3: AUSFÜHRUNG
# ==========================

print("--- Funktion 1: Stammgäste ---")
stammgaeste_finden(event_daten, "Sommerfest", "Halloween")

print("\n--- Funktion 2: Exklusive Gäste ---")
exklusive_gaeste(event_daten, "Sommerfest", "Halloween")

print("\n--- Funktion 3: Alle einzigartigen Gäste ---")
alle_einzigartigen_gaeste(event_daten)
