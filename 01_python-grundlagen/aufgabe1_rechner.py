#Eingabe Vor-Nachname
#Eingabe Alter+5
#Einfache Rechner
#Gibt man 2 zahlen und opertor
name = input("Enter your first and last name: ")
age = int(input("Enter your age: "))
age_five = age + 5
print("You will be " ,age_five ," in five years")
num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    result = num1 + num2
    print("Result of addition:", result)

elif operator == "-":
    result = num1 - num2
    print("Result of subtraction:", result)

elif operator == "*":
    result = num1 * num2
    print("Result of multiplication:", result)

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result of division:", result)
    else:
        print("Error: Division by zero, Number cannot be divided by 0(Infinity)")

else:
    print("Invalid operator")
