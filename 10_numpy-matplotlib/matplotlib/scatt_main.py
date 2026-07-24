import matplotlib.pyplot as plt
import numpy as np


np.random.seed(42)

x1 = np.random.normal(5,1,50) # (Mittelwert, Standardabweichung, Anzahl)
y1 = np.random.normal(5,1,50)

x2 = np.random.normal(8,1.5,50)
y2 = np.random.normal(8,1.5,50)

x3 = np.random.normal(3,1.2,50)
y3 = np.random.normal(9,1.2,50)


plt.scatter(x1,y1, color="green", label="Group A", alpha=0.7, edgecolors="w", s=60)
plt.scatter(x2,y2, color="blue", label="Group B", alpha=0.7, edgecolors="w", s=60)
plt.scatter(x3,y3, color="orange", label="Group C", alpha=0.7, edgecolors="w", s=60)

plt.title("Scatter Plot")
plt.xlabel("X Axis Label")
plt.ylabel("Y Axis Label")

plt.legend(title="Katagorien") #, loc= "upper right"

# plt.savefig("scatter_plot_with_legend_1.png",bbox_inches="tight", dpi=150)
# plt.close()
plt.show()