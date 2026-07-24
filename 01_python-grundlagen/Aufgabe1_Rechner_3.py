# CopyLeft 31.03.2026.
# CC BY anonym Krull
# Author anonym Krull

z1 = float(input("Geben sie die erste Zahl ein: "))
z2 = float(input("Geben sie die zweite Zahl ein: "))


operator = input("Enter a Operator +,-,*,/: ")

if operator == "+":
#    pass
    print(z1 + z2)
elif operator =="-":
#    pass
    print(z1 - z2)
elif operator == "*":
#    pass
    print(z1 * z2)
elif operator == "/":
#     pass
    print(z1 / z2)
else: 
    print("Error: falscher Operaor")