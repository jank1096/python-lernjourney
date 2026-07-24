# try- except
try:
    zahl = int(input("Gib ein Zahl ein:"))
    ergebnis = 10 / zahl
    print(f"Das Ergebnis ist {ergebnis}")
  
except ZeroDivisionError:
    print("Fehler: Du kannst nicht durch Null teilen!")
except ValueError:
    print("Fehler: Das war keine gültige Zahl!")    

else:
    print("Programm erfolgreich durchgeführt!")
finally:
    print("Ich bin immer da")


