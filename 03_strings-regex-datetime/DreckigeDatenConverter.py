#Der "Dreckige" Daten-Konverter

#Die Eingangsdaten
raw_data = " nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com "


# 1. Leerzeichen entfernen:
leerzeichen = raw_data.strip()

# 2. Aufteilen:
aufteilte_data = leerzeichen.split(";")
print(aufteilte_data)


# 3. Name formatieren

#name = aufteilte_data[0].replace("nAME: ", "").title()
name = aufteilte_data[0].split(":")[1].title()

# 4. E-Mail säubern:

#email = aufteilte_data[2].replace("eMaIl: ", "").lower().replace("googlemail.com", "gmail.com")
email = aufteilte_data[2].split(":")[1].lower().replace("googlemail.com", "gmail.com")
# 5. ID extrahieren
#id_user = aufteilte_data[1].strip().replace("iD: ", "")

id_user = aufteilte_data[1].split(":")[1]
# 6. Endergebnis drucken
print(f"""PROFIL: {name}
NUMMER: {id_user}
KONTAKT:{email}""")