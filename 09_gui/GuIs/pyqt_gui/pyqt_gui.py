from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton


app = QApplication([])
window = QWidget()
layout = QVBoxLayout()

label = QLabel("Hello")
button = QPushButton("Click Me!")

layout.addWidget(label)
layout.addWidget(button)

window.setLayout(layout)
window.setWindowTitle("Hello QT")
window.show()

app.exec()