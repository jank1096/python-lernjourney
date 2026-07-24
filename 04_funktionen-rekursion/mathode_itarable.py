# map, filter, reduce, zip
# Break, Continue

alter = 18

if alter >= 18:
    print("Du bist volljährig.")
else:
    print("Du bist noch ein Kind!")

note = 34

if note == 1:
    print("Sehr gut!")
elif note == 2:
    print("Gut!")
elif note == 3:
    print("Befriedigend")
else:
    print("Error!")


status = "Erwachsen" if alter>=18 else "Kind"

print(status)

names = ["Alena","anonym","anonym","anonym"]

for name in names:
    print(name)


for i in range(1,6):
    print(i)

for i, name in enumerate(names):
    print(f"Platz {i+1}: {name}")


produkte = ["Tee","Kaffee"]
preise = [2.50, 1.80]

for produkt, preis in zip(produkte, preise):
    print(f"{produkt} kostet {preis}")


for zahl in range(1,10):
    if zahl == 5:
        continue
    elif zahl == 6:
        continue
    if zahl == 9:
        break
    print(zahl)

print("-"*20)
for i in range(1, 100):
    if i%2 != 0:
        continue
    print(i)
    # if i % 2 == 0:
    #     print(i)

counter = 0
while True:
    counter +=1
    print(f"{counter}")
    if counter == 2:#37843:
        break

operator = input("Enter an Operator(+,-,*,/):")

match operator:
    case '+':
        print(f"5 + 4 = {5+4}")
    case '-':
        pass
    case '*':
        pass
    case '/':
        pass
    case _:
        print("Not Available")

# 10x Hello ausgeben
for _ in range(10):
    print("Hello")

x_liste = ["Hello" for _ in range(10)]
print(*x_liste)