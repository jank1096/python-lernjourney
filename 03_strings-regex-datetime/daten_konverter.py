raw_data = " nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com "

# ==========================
#  SCHRITT 1: LEERZEICHEN ENTFERNEN
# ==========================

# .strip() entfernt Leerzeichen am Anfang und Ende des Strings
data = raw_data.strip()
print(data)
# → nAME: mAx mÜlLeR ; iD: 42 ; eMaIl: MAX.M@googleMAIL.com


# ==========================
#  SCHRITT 2: AUFTEILEN
# ==========================

# .split(";") zerlegt den String an jedem Semikolon → gibt eine Liste zurück
teile = data.split(";")
print(teile)
# → ['nAME: mAx mÜlLeR ', ' iD: 42 ', ' eMaIl: MAX.M@googleMAIL.com ']

# Jedes Teil hat noch Leerzeichen am Rand → nochmal .strip() auf jeden Teil
name_teil = teile[0].strip()  # → 'nAME: mAx mÜlLeR'
id_teil = teile[1].strip()  # → 'iD: 42'
email_teil = teile[2].strip()  # → 'eMaIl: MAX.M@googleMAIL.com'


# ==========================
#  SCHRITT 3: NAME FORMATIEREN
# ==========================

# .replace("alt", "neu") ersetzt einen Textteil durch einen anderen
# Wir entfernen "nAME: " indem wir es durch "" (nichts) ersetzen
name = name_teil.replace("nAME: ", "")
print(name)  # → mAx mÜlLeR

# .title() macht den ersten Buchstaben jedes Wortes groß, den Rest klein
name = name.title()
print(name)  # → Max Müller


# ==========================
#  SCHRITT 4: E-MAIL SÄUBERN
# ==========================

# "eMaIl: " entfernen
email = email_teil.replace("eMaIl: ", "")
print(email)  # → MAX.M@googleMAIL.com

# .lower() macht alles klein
email = email.lower()
print(email)  # → max.m@googlemail.com

# "googlemail.com" durch "gmail.com" ersetzen
email = email.replace("googlemail.com", "gmail.com")
print(email)  # → max.m@gmail.com


# ==========================
#  SCHRITT 5: ID EXTRAHIEREN
# ==========================

# "iD: " entfernen → nur die Zahl bleibt als String übrig
id_str = id_teil.replace("iD: ", "")
print(id_str)  # → 42


# ==========================
#  SCHRITT 6: ENDERGEBNIS
# ==========================

# Multiline f-String für saubere Ausgabe
print(
    f"""
PROFIL:   {name}
NUMMER:   {id_str}
KONTAKT:  {email}
"""
)
