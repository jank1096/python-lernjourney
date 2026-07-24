import matplotlib.pyplot as plt


days = ["Mo","Di","Mi","Do","Fr"]  # Tage
errors = [5,7,4,6,3]               # Fehler
production = [100,120,110,130,125] # Produktion


fig, axs = plt.subplots(2,1)

# Fehlertrend

axs[0].plot(days, errors, marker='o')
axs[0].set_title("Fehler pro Tag")
axs[0].set_ylim(0, max(errors)+2)
axs[0].set_xlabel("Tag")
axs[0].set_ylabel("Anzahl Fehler")

# Produktion
axs[1].bar(days, production)
axs[1].set_title("Produktion pro Tag")

plt.tight_layout()
plt.show()