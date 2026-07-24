from PyQt6.QtWidgets import *

def on_click():
    print("Hello from QT6!")

def show_text():
    print(input.text())

app = QApplication([])
window = QWidget()
layout = QVBoxLayout()

button = QPushButton("Click Me!")
button.clicked.connect(on_click)

input = QLineEdit()
button1 = QPushButton("Read TextEdit")
button1.clicked.connect(show_text)

layout.addWidget(button)
layout.addWidget(input)
layout.addWidget(button1)

window.setLayout(layout)
window.setWindowTitle("My App with Events")
window.show()
app.exec()