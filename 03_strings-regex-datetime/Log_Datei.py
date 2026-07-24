# CopyLeft 2026-04-09
# CC BY anonym Krull
# Author anonym Krull

import re
# Gültiges format finden // Regex Pattern
# Gruppen: Zeitstempel - Level - User-ID - Nachricht

# Enumerate Loop if falsch: f"Zeile {Index} wird übersprungen: {inhalt}

# Daten sammeln Liste [{Dict - Error einträge}]

# formatieren %foramtierung: Gesamtzahl verarbeitete Line
# .format() Methode Liste mit ID die Error hatten
# f-strings = saubere Tabelle erstellen ( Multiline wahrscheinlich schneller und leichter)

raw_logs = [ 
    "2026-04-09 10:01:22 [ERROR] User: ID_425 - Verbindung fehlgeschlagen", 
    "Anmerkung: Wartung wurde durchgeführt",  # Diese Zeile ignorieren 
    "2026-04-09 10:05:15 [INFO] User: ID_102 - Login erfolgreich", 
    "2026-04-09 10:10:45 [ERROR] User: ID_425 - Timeout beim Laden", 
    "KRITISCHER FEHLER: Stromausfal",         # Diese Zeile ignorieren
    "2026-04-09 10:15:00 [ERROR] User: ID_999 - Datenbank nicht erreichbar"
]


pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(ERROR|INFO)\] User: (ID_\d+) - (.+)"


Errors = []


for index, log in enumerate(raw_logs):
    match = re.match(pattern, log)
    if match:
        zeit = match.group(1)
        level = match.group(2)
        user = match.group(3)
        nachricht = match.group(4)

        print(f"""
==========================================
Zeit:       {zeit}
Level:      {level}
User:       {user}
Nachricht:  {nachricht}
==========================================""")


        if level == "ERROR":
            Errors.append({
                "Zeit": zeit,
                "Level": level,
                "User": user,
                "Nachricht": nachricht
            })
    else:
        print(f"Zeile {index} wird übersprungen: {log}")


error_dic = {}
for e in Errors:
    user = e["User"]
    if user in error_dic:
        error_dic[user] += 1
    else:
        error_dic[user] = 1
        print(error_dic)


print("-------- FEHLER-BERICHT --------")

print("Insgesamt %d Zeilen analysiert." % len(raw_logs))
user_ids = []

for user in error_dic.keys():
    nummer = user.split("_")[1]
    user_ids.append(nummer)
    print("Gefundene Fehler-IDs: {}".format(user_ids))

print("\nDetails:")
for e in Errors:
    u_id = e["User"].split("_")[1]
    print(f"[{e['Zeit']}] User {u_id} meldete: {e['Nachricht']}")