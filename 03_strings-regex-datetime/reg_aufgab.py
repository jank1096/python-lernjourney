import re

raw_logs = [
    "2026-04-09 10:01:22 [ERROR] User: ID_425 - Verbindung fehlgeschlagen",
    "Anmerkung: Wartung wurde durchgeführt", # Diese Zeile ignorieren
    "2026-04-09 10:05:15 [INFO] User: ID_102 - Login erfolgreich",
    "2026-04-09 10:10:45 [ERROR] User: ID_425 - Timeout beim Laden",
    "KRITISCHER FEHLER: Stromausfall", # Diese Zeile ignorieren (kein Zeitstempel)
    "2026-04-09 10:15:00 [ERROR] User: ID_999 - Datenbank nicht erreichbar"
]

log_pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[([A-Z]+)\] User: ID_(\d+) - (.*)"

error_details = []
error_counts = {}

valid_count = 0

for index, line in enumerate(raw_logs):
    match = re.search(log_pattern, line)

    if match:
        valid_count += 1

        zeit = match.group(1)
        level = match.group(2)
        user_id = match.group(3)
        nachricht = match.group(4)

        if level == "ERROR":
            error_details.append({"zeit":zeit, "id":user_id, "msg":nachricht})

            error_counts[user_id] = error_counts.get(user_id, 0) + 1
    else:
        print(f"Zeile {index} wird übersprungen: {line}")

print("\n" + "-"*40)

print("Analyse abgeschlossen. Verarbeitete Zeilen: %d"% len(raw_logs))

user_liste = list(error_counts.keys())
print("User mit Fehlern: {}".format(user_liste))

print(f"\n{'ZEIT':<19} | {'USER':<5} | {'FEHLERMELDUNG'}")
print("-"*40)
for error in error_details:
    print(f"{error['zeit']:<10} | {error['id']:<5} | {error['msg']}")
