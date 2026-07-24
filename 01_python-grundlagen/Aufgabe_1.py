# s = "This is a String (Text)"

# print(s)

# print(len(s))

# print (s.lower())

# print(s.upper())

# print(s.find("Text"))

# print(s.replace("a", "x"))

# print(s[5:10])

# 'name = input("Enter your full name:")
# print(name)

# num1 = int(input("Enter AgeR:"))
# print(num1 * 5)

# num2 = int(input("Enter Number:"))
# print(num2 / 5)

# # Eingabe Vor-Nachname
# # Eingabe Alter + 5

# # Einfacher Rechner mit float zahlen
# # Gibt man 2 zahlen und operator

# operator = input("Enter a operator (+,*,/,-):")

# if operator == "+":
#     pass
#     #print (z1 + z2)
# elif operator == "-":
#     pass
# elif operator == "/":
#     pass
# elif operator == "*":
#     pass
#     print ()
# #...
# #...
# else:
#     print("Error")'


num1 = int(input("Enter AgeR: "))
print(num1 * 5)

num2 = int(input("Enter Number: "))
print(num2 / 5)

# Eingabe Vor-Nachname
vorname = input("Vorname: ")
nachname = input("Nachname: ")
print(f"Hallo {vorname} {nachname}")

# Eingabe Alter + 5
alter = int(input("Gib dein Alter ein: "))
print(f"Dein Alter in fünf Jahren: {alter + 5}")

# Einfacher Rechner mit float zahlen

z1 = float(input("Erste Zahl: "))
z2 = float(input("Zweite Zahl: "))

operator = input("Enter a operator (+,*,/,-): ")

if operator == "+":
    print(f"Ergebnis: {z1 + z2}")
elif operator == "-":
    print(f"Ergebnis: {z1 - z2}")
elif operator == "/":
    if z2 != 0:
        print(f"Ergebnis: {z1 / z2}")
    else:
        print("Error: Division durch Null ist nicht erlaubt.")
elif operator == "*":
    print(f"Ergebnis: {z1 * z2}")
else:
    print("Error: Ungültiger Operator")