raw_data = " nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com "

# 1. Leerzeichen entfernen
clean_data = raw_data.strip()

# 2. Den String zerlegen
teile = clean_data.split(";")

# 3. Name formatieren
name_teil = teile[0].replace("nAME:", "").strip()
name_final = name_teil.title()  # Macht aus "mAx mÜlLeR" -> "Max Müller"

# 4. ID extrahieren
id_final = teile[1].replace("iD:", "").strip()

# 5. E-Mail säubern
email_teil = teile[2].replace("eMaIl:", "").strip()
email_klein = email_teil.lower()
email_final = email_klein.replace("googlemail.com", "gmail.com")

# 6. Endergebnis
print(f"PROFIL:  {name_final}")
print(f"NUMMER:  {id_final}")
print(f"KONTAKT: {email_final}")