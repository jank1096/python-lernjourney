z1 = float(input("Erste Zahl (z1): "))
z2 = float(input("Zweite Zahl (z2): "))
operator = input("Enter a Operator (+, *, /, -): ")

if operator == "+":
    print("Ergebnis:", z1 + z2)
    
elif operator == "-":
    print("Ergebnis:", z1 - z2)
    
elif operator == "*":
    print("Ergebnis:", z1 * z2)
    
elif operator == "/":
    if z2 != 0:
        print("Ergebnis:", z1 / z2)
    else:
        print("Fehler: Division durch Null ist nicht erlaubt.")
        
else:
    print("Ungültiger Operator!")
