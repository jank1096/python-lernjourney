from matplotlib import pyplot as plt
# import matplotlib.pyplot as plt
import numpy as np


#Linien Diagramm
x = [1,2,3,4]
y = [10,20,25,30]

# Line Plot
# plt.plot(x,y)
# plt.title("Einfaches Diagramm")
# plt.xlabel("Zeit")
# plt.ylabel("Wert")

# BalkenDiagramm

x_blk = ["A","B","C"]
y_blk = [5,7,3]

# plt.bar(x_blk,y_blk)
# plt.title("Einfaches Diagramm")
# plt.xlabel("Abteilung")
# plt.ylabel("Wert")


# Histogramm
# data = np.random.randn(100)

# plt.hist(data,bins=10)

# Scatter Plot

x1 = [2,4,6,8]
y1 = [8,12,16,22]

plt.scatter(x,y, label = "Data A")
plt.scatter(x1,y1, label = "Data B")


plt.title("Einfaches Diagramm")
plt.xlabel("Zeit")
plt.ylabel("Wert")

plt.grid(True)
plt.legend()

plt.show()