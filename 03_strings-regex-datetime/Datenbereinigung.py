# 07.04.2026
# License: 
# Author: Sagar Jalili



#Die Eingangsdaten:
raw_data = " nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com " 
#1. Leerzeichen entfernen:
raw_data = raw_data.strip()
print(raw_data)

#2. Aufteilen:
raw_data = raw_data.split(";")#Teilt einen String
                              #in eine Liste anhand eines Trennzeichens.
print(raw_data)

#3. Name formatieren: 
#raw_data = raw_data.replace(" nAME: mAx mÜlLeR ", "Max Müller")
# replace() funktioniert nur bei Strings
# Nach split() hast du eine Liste
raw_data[0] = "Max Müller"
print(raw_data)

# #4. E-Mail säubern: 
# raw_data = raw_data.remove("eMaIl")
raw_data[2] = raw_data[2].lower()
print(raw_data)
raw_data[2] = raw_data[2].replace(' email: max.m@googlemail.com', "max.m@gmail.com" )
print(raw_data)

# #5. ID extrahieren: 
raw_data[1] = raw_data[1].replace("iD:", "")
raw_data[1] = raw_data[1].strip()
print(raw_data)

# #Endergebnis drucken
profil = raw_data[0]
nummer = raw_data[1]
kontakt = raw_data[2]
print(f"""PROFIL:\t\t{profil}
NUMMER:\t\t{nummer}
KONTAKT:\t{kontakt}""")