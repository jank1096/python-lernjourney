# CopyLeft 2026-04-07
# CC BY anonym Krull
# Author anonym Krull

# Daten ordentlich Konvertieren durch:
# Leerzeichen entfernen
# Aufteilen ( Name, ID, Email)
# Name formatieren = name entfernen - Title Case - ← Max Müller
# Email säubern = "Key" wegnehmen wie bei NameError
# alles in lowercase
# googlemail.com → gmail.com 
# ID extrahieren
# Endergebnis Drucken 

raw_data =  " nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com " 
# print(raw_data)

leer = raw_data.strip()
print(leer)

spl = leer.split(";") # liste erstellt
print(spl)
# 0 name, 1 ID, 2 Email
spl[0] = spl[0].strip()  # Strip für die restlichen leerzeihen
spl[1] = spl[1].strip()  
spl[2] = spl[2].strip()

name = spl[0].replace("nAME: ", "") # ersetzen muss genau gleich wie der String sein!
name = name.title() # title() sorgt für ersten buchstaben Groß rest klein // normale schreibweise

email = spl[2].replace("eMaIl: ", "") # wieder ersetzen mit "NIX"
email = email.lower() #alles klein
email = email.replace("googlemail.com", "gmail.com")

nummer = spl[1].replace("iD: ", "")

print(f"""
      Profil:   {name}
      Nummer:   {nummer}
      Kontakt:  {email}""")