from PyQt6.QtWidgets import *



app = QApplication([])
window = QWidget()
layout = QGridLayout()
window.resize(500,400)

btn = QPushButton("Click Me!")
btn.clicked.connect(lambda : print("Clicked!"))
btn.pressed.connect(lambda : print("Pressed!"))
btn.released.connect(lambda : print("Released!"))

txt = QLineEdit()
txt.textChanged.connect(lambda : print("Changes!"))
txt.textEdited.connect(lambda : print("Edited!"))
txt.returnPressed.connect(lambda : print("Enter Pressed!"))
txt.editingFinished.connect(lambda : btn.setFocus())

listw = QListWidget()
listw.addItems(["Audi","VW","Ford","BMW"])
listw.itemClicked.connect(lambda item : print(item.text()))
#listw.itemClicked.connect(lambda : print(listw.currentItem().text()))
listw.itemDoubleClicked.connect(lambda : print("Double Clicked:",listw.currentItem().text()))
listw.currentItemChanged.connect(lambda : print("Changed"))

combo = QComboBox()
combo.addItems(["Audi","BMW","VW","Ford","BMW"])
combo.currentIndexChanged.connect(lambda : print("Index Changed"))
combo.currentTextChanged.connect(lambda : print("Text Changed"))

slider = QSlider()
slider.setRange(0,10)
slider.valueChanged.connect(lambda v: print(v))
slider.sliderPressed.connect(lambda : print("Slider pressed"))
slider.sliderReleased.connect(lambda : print("Released!"))

spin = QSpinBox()
spin.setRange(0,10)
spin.valueChanged.connect(lambda v: print(v))

layout.addWidget(btn)
layout.addWidget(txt)
layout.addWidget(listw)
layout.addWidget(combo)
layout.addWidget(slider)
layout.addWidget(spin)

window.setLayout(layout)
window.show()
app.exec()