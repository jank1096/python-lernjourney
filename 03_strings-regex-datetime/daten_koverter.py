# Der "Dreckige" Daten-Konverter

raw_data = " nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com "

# 1. Leerzeihen entfernen
sauber = raw_data.strip()

# 2. Aufteilen
teilen = sauber.split(';')

# 3. Formaierung
name_geteilt = teilen[0].strip()
name = name_geteilt.replace("nAME:", "").strip().title()

# 4. säubern
email_sauber = teilen[2].strip()
email = email_sauber.replace("eMaIl:", "").strip().lower()
email = email.replace("googlemail.com", "gmail.com")

# 5. extrahieren
id_extrahieren = teilen[1].strip()
zahl = id_extrahieren.replace("iD:", "").strip()

# 6. endergebnis
print(f"""PROFIL:  {name}
Nummer:  {zahl}
Kontakt: {email}""")