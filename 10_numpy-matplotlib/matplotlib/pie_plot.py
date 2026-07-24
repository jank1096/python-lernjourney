import matplotlib.pyplot as plt


products = ["Apfel","Banana","Kirsche","Datteln"]
share = [30,45,15,10]

plt.pie(share, labels=products, autopct="%1.1f%%", startangle=90)

plt.title("Markenanteile der Produkte")

plt.axis("equal")

plt.show()