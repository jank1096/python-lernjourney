try:
    datei = open("daten.txt","r")
    inhalt = datei.read()
except FileNotFoundError:
    print("Die Datei wurde nicht gefunden!")
else:
    print("Datei erfolgreich gelesen!")

finally:
    if 'datei' in locals():
        datei.close()
        print("Datei-Ressource wurde freigegeben.")
