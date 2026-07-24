import matplotlib.pyplot as plt


days = ["Mo","Di","Mi","Do","Fr"]
errors = [5,7,4,6,3]

plt.plot(days, errors, marker="o")

plt.title("Fehler pro Tag")
plt.xlabel("Tag")
plt.ylabel("Anzahl Fehler")

plt.grid()

plt.show()