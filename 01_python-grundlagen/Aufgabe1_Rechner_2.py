# name = "Jan"
# fach = 'DP'

# print("hello",name, fach)

# zahl1 = 5
zahl2 = 3.14

# result = zahl1 + zahl2

# print(result)

# print(type(name))

# s = "this is a String (Text)"

# print(s)

# length = len(s)
# print(length)

# print(len(s))

# print(s.lower())

# print(s.upper())

# print(s.find("Text"))

# print(s.replace("a","x"))

# print(s[5:10])

# print(5*5)
# print(5+10)
# print(51/2)
# print(51//2)
# print(10%3)
# print(3**3)

# name = input("enter your name:")
# print(name)

# num1 = int(input("enter a number:"))
# print(num1*5)

# einfacher Rechner
# Gibt man 2 Zahlen und operator

# operator = input("enter a operator (+,*,/,-):")

# if operator == "+":
#    pass
# print(z1+z2)
# elif operator == "-":
#    pass
# elif operator == "/":
#    pass
# ...
# ...

# else:
#    print("Error")


Vorname = input("enter your vorname:")
Nachname = input("enter your.Nachname:")
print("Hello", Vorname, Nachname)
Alter = int(input(" enter your age:"))
print(Alter + 5)

num1 = float(input("enter a number"))
num2 = float(input("enter a number"))
operator = input("enter a operator (+,*,/,-):")

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "/":
    print(num1 / num2)
elif operator == "*":
    print(num1 * num2)
else:
    print("Error")
