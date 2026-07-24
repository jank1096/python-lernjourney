import re

raw_logs = [ "2026-04-09 10:01:22 [ERROR] User: ID_425 - Verbindung fehlgeschlagen", 
            "Anmerkung: Wartung wurde durchgeführt", 
            "2026-04-09 10:05:15 [INFO] User: ID_102 - Login erfolgreich", 
            "2026-04-09 10:10:45 [ERROR] User: ID_425 - Timeout beim Laden", 
            "KRITISCHER FEHLER: Stromausfall",  
            "2026-04-09 10:15:00 [ERROR] User: ID_999 - Datenbank nicht erreichbar" ]

#muster_pattern = r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[[A-Z]+\] (User: ID_(\d{3})) - ([A-Za-z ]+)$"
print("-"*100)
muster_pattern = r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(ERROR|INFO)\] User: ID_(\d{3}) - (.+)$"

for line in raw_logs:
    match = re.match(muster_pattern, line)
    if match:
        Zeitstempel = match.group(1)
        level = match.group(2)
        user_id = match.group(3)
        message = match.group(4)
        
        print(Zeitstempel, level, user_id, message)


# for line in raw_logs:
#     if re.match(muster_pattern, line):
#         print(line)

error_logs = []
error_count = {}
print("-"*100)
for index, line in enumerate(raw_logs, 1):
    match = re.match(muster_pattern, line)

    if not match:
        print(f"Zeile {index} wird übersprungen: {line}")
        continue

    # Werte einzeln holen 
    timestamp = match.group(1)
    level = match.group(2)
    user_id = match.group(3)
    message = match.group(4)

    if level == "ERROR":
        # Fehler speichern
        error_entry = {
            "timestamp": timestamp,
            "user_id": user_id,
            "message": message
        }
        error_logs.append(error_entry)

        # Fehler zählen 
        if user_id in error_count:
            error_count[user_id] += 1
        else:
            error_count[user_id] = 1



# --- FEHLER-BERICHT ---
print("-"*100)
print("\n--- FEHLER-BERICHT ---")

# 🔹 1. % Formatierung
print("Insgesamt %d Zeilen analysiert." % len(raw_logs))

# 🔹 2. .format() Methode
print("Error_count = ",error_count)
#print("Gefundene Fehler-IDs: {}".format(list(error_count.keys())))
print("Gefundene Fehler-IDs: {}".format(error_count.keys()))
# 🔹 3. f-Strings 
print("-"*100)
print("Details:")
for entry in error_logs:
    # nur Uhrzeit extrahieren
    time = entry["timestamp"].split()[1]
    print(f"[{time}] User {entry['user_id']} meldete: {entry['message']}")




