import matplotlib.pyplot as plt


years = [2019,2020,2021,2022,2023,2024,2025]

apple_data = [50,65,70,80,88,93,100]
banan_data = [33,40,57,63,70,85,95]


plt.plot(years, apple_data, label = "Apfel", marker = 'o', color = "red")

plt.plot(years, banan_data, label= "Banane", marker ='s', color="orange")


plt.title("Umsatzentweicklung pro Jahr")
plt.xlabel("Jahr")
plt.ylabel("Umsatz in Tsd. €")

plt.legend()

plt.show()