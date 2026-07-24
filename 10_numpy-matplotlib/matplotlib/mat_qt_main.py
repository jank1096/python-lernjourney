from PyQt6.QtWidgets import *
import random

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureConvas
#from matplotlib.backends.backend_qtagg import NavigationToolbar2QT 
from matplotlib.figure import Figure


def update_plot(axes, canvas):
    x = list(range(10))
    y = [random.randint(0,100) for _ in range(10)]

    axes.cla()

    axes.plot(x,y, marker='s', color='teal', linestyle='--', label="live data")
    axes.set_title("Plot Diagramm with Random")
    axes.set_xlabel("X-Achse")
    axes.set_ylabel("Y-Achse")
    axes.legend()

    canvas.draw()


app = QApplication([])
window = QWidget()
window.setWindowTitle("QT with Matplotlib")
window.resize(600,400)
layout = QVBoxLayout(window)

fig = Figure(figsize=(5,4), dpi=150)
axs = fig.add_subplot(111)

canvas = FigureConvas(fig)

button = QPushButton("Update Data")
button.clicked.connect(lambda:update_plot(axs, canvas))

layout.addWidget(canvas)
layout.addWidget(button)

update_plot(axs, canvas)



window.show()

app.exec()
