import matplotlib.pyplot as plt


fig, axs = plt.subplots(2,2) #(nrows=2,ncols=2,figsize=(8,6))

axs[0,0].plot([1,2,3],[1,4,9])
axs[0,0].set_title("Quadrat")

axs[0,1].bar(["A","B","C"], [5,6,7])
axs[0,1].set_title("Vergleich")

axs[1,0].hist([1,2,2,3,3,3], bins=3)
axs[1,0].set_title("Vertilung")

axs[1,1].scatter([1,2,3],[3,2,1])
axs[1,1].set_title("Zusammenhang")

plt.tight_layout()
plt.show()