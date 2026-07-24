import matplotlib.pyplot as plt

products = ["Apfel","Banana","Kirsche","Datteln"]
sold = [50,75,30,45]

plt.bar(products,sold, color="green")


plt.title("Verkäufe pro Produkt")
plt.xlabel("Produkt")
plt.ylabel("Anzahl verkauft")

plt.show()