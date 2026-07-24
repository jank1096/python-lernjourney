from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
import time
import random

def start_progress():
    for i in range (0,101):
        time.sleep(0.05)
        progress.setValue(i)
        

app = QApplication([])
window = QWidget()
layout = QGridLayout()

#QSpinBox
spin = QSpinBox()
spin.setRange(0,10)

spin_value = spin.value()

#QDoubleSpinBox
dspin = QDoubleSpinBox()
dspin.setRange(0.0,10.0)
dspin.setValue(3.14)
dspin.setSingleStep(0.5)

#QSlider
slider = QSlider()
slider.setOrientation(Qt.Orientation.Horizontal)
slider_value = slider.value()

#QProgressBar
progress = QProgressBar()
progress.setRange(0,100)
#progress.setValue(random.randint(0,100))
progress.setValue(0)
progress_value = progress.value()

button = QPushButton("Start Progress")
button.clicked.connect(start_progress)

layout.addWidget(spin)
layout.addWidget(dspin)
layout.addWidget(slider)
layout.addWidget(progress)
layout.addWidget(button)

window.setLayout(layout)
window.show()
app.exec()