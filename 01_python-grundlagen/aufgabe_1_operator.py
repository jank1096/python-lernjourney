#Copyleft 31.03.2026
#Autorin: anonym Luna Samanta

firstname = input("Enter your firstname: ")
lastname = input("Enter your lastname: ")

print("Hello", firstname, lastname)

age= int(input("Enter your age: "))
print("Your age +5 is: ", age+5)

while True:

    z1 = float(input("Geben Sie eine Zahl ein: "))
    z2 = float(input("Geben Sie eine weitere Zahl ein: "))

    operator= input("Enter an operator: ")



    if operator == "+":
        print (z1+z2)
    elif operator == "-":
        print (z1-z2)
    elif operator == "*":
        print (z1*z2)
    elif operator == "/":
        print (z1/z2)
    else:
        print("Try again.")

