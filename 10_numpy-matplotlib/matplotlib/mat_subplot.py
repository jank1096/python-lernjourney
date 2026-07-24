import matplotlib.pyplot as plt


plt.subplot(2,1,1) # 2 Zeilen, 1 Spalte, Plot 1

plt.plot([1,2,3],[1,4,8])
plt.title("Plot 1")


plt.subplot(2,1,2) #  2 Zeilen, 1 Spalte, Plot 2

plt.plot([1,2,3],[1,2,3])
plt.title("Plot 2")


plt.tight_layout()

plt.show()
