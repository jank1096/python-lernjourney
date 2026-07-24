import re


raw_logs = [
    "2026-04-09 10:01:22 [ERROR] User: ID_425 - Verbindung fehlgeschlagen",
    "Anmerkung: Wartung wurde durchgeführt", 
    "2026-04-09 10:05:15 [INFO] User: ID_102 - Login erfolgreich",
    "2026-04-09 10:10:45 [ERROR] User: ID_425 - Timeout beim Laden",
    "KRITISCHER FEHLER: Stromausfall", 
    "2026-04-09 10:15:00 [ERROR] User: ID_999 - Datenbank nicht erreichbar"
]

# 1= Zeitstempel, 2=Level, 3=User-ID, 4=Nachricht

log_pattern = r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(\w+)\] User: ID_(\d+) - (.*)$"

error = []
user_error = {}

for index, line in enumerate(raw_logs):                         # Brauche ich um den Fehler zu finden
    match = re.search(log_pattern, line)
    
    if not match:                                               # Passt die Zeile oder nicht
        print(f"Zeile {index} wird übersprungen: {line}")
        continue                                                # Sagt mir ob die Zeile "kaputt" ist
    
    timestamp, level, user_id, message = match.groups()         # Gibt mir die Gruppen aus
    
    if level == "ERROR":                                        # Gibt mir nur die Fehler die ich will nicht das Andere
        error.append({
            "time": timestamp.split(" ")[1],                    # Teilt meine Zeit auf, Jahr, Uhrzeit etc.
            "user": user_id,
            "msg": message
        })
        
        user_error[user_id] = user_error.get(user_id, 0) + 1    # Befüllt mein Dictionary

print("\n========== Fehlerbericht ==========")

print("Insgesamt %d Zeilen analysiert." % len(raw_logs))

error_id = list(user_error.keys())
print("Gefundene Fehler-IDs: {}".format(error_id))

print("\nDetails:")
for entry in error:
    print(f"[{entry['time']}] User {entry['user']} meldete: {entry['msg']}")

# Grp 1 (Timestamp): Zeilenanfang -> Suche 4 Ziffern (Jahr) -> Such ein Bindestrich (-) -> Suche 2 Ziffern (Monat,Tag,Stunde) -> () Speicher alles in ein Block
# Grp 2 (Log-Level): Such Leerzeichen \s -> Such eine eckige Klammer \[ \] -> Such ein Wort egal wie lang (\w+)
# Grp 3 (User-ID): Suche User-ID User: ID_ -> Erfasse die Ziffern der ID (\d+)
# Grp 4 (Nachricht): Suche Leerzeichen, Bindestrich, Leerzeichen \s-\s -> Nimm den kompletten Rest (.*) -> Ende der Zeile $
# r"..." = Raw String "Ignoriere alle speziellen Backslash-Bedeutungen von Python"
# \d = Ziffer (digit)
# \w = Wort (word)
# \s = Leerraum (space)
# \b = Wortgrenze Anfang oder Ende (boundary)
# \D = Alles was keine Ziffer ist (Buchstaben etc.)
# \W = Alles was kein Wort ist (Leer, Sonderzeichen)
# \S = Alles was kein Leerraum ist (Sichtbares)
# ^ = Zeilenanfang
# $ = Zeilenende
# . = Jedes beliebige Zeichen
# * = Egal wie oft
# + = Muss min. 1x oder öfter vorkommen
# [ = Start eines Befehls
# \[ = SUCHE eine eckige Klammer

# Das Muster ^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(\w+)\] User: ID_(\d+) - (.*)$ bricht wie folgt auf:
# ^: Zeilenanfang.
# (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}): Gruppe 1 fängt das Datum und die Zeit ein (z. B. 2026-04-09 10:01:22).
# \s: Ein Leerzeichen.
# \[(\w+)\]: Gruppe 2 fängt das Wort innerhalb der eckigen Klammern ein (ERROR oder INFO).
# User: ID_(\d+): Gruppe 3 isoliert die numerische ID nach dem Präfix "ID_".
#  - (.*)$: Gruppe 4 nimmt alles nach dem Bindestrich bis zum Zeilenende auf.