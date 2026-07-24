from PyQt6.QtWidgets import *


def on_click():
    print(f"{input.text()}\n {textedit.toPlainText()}\n {check.isChecked()}\n{combo.currentText()}\n{listw.currentItem().text()}")

# Application
app = QApplication([])

# Window
window = QWidget()

# Layout
layout = QGridLayout()

# QLabel
lbl = QLabel("Hello QT!")
lbl.setText("New Hello!")

# QPushButton
btn = QPushButton("Click Me!")
btn.clicked.connect(lambda : lbl.setText("Hello from BTN"))

#QLineEdit
input = QLineEdit()
text = input.text()
input.setPlaceholderText("Enter your name:")

#QTextEdit
textedit= QTextEdit()
textedit.setPlainText("Multiline .....")

#QCheckBox
check = QCheckBox("Agree License!")
bool = check.isChecked()

#QRadioButton
radio1 = QRadioButton("Male")
radio2 = QRadioButton("Female")

# QComboBox
combo = QComboBox()
combo.addItems(["Audi","VW","Ford","BMW"])
combo_selected = combo.currentText()

# QListWidget
listw = QListWidget()
item = QListWidgetItem("Milch")
listw.addItem(item)
listw.addItem("Banana")
listw.addItem("Apfel")
listw.setCurrentItem(item)
listw_selected = ""
if listw.currentItem():
    listw_selected = listw.currentItem().text()

call_btn = QPushButton("Call All!")
call_btn.clicked.connect(on_click)

# Add QWidgets to layout
layout.addWidget(lbl)
layout.addWidget(btn)
layout.addWidget(input)
layout.addWidget(textedit)
layout.addWidget(check)
layout.addWidget(radio1)
layout.addWidget(radio2)
layout.addWidget(combo)
layout.addWidget(listw)
layout.addWidget(call_btn)

window.setLayout(layout)
window.show()
app.exec()