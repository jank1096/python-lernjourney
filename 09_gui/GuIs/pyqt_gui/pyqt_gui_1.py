from PyQt6.QtWidgets import *

app = QApplication([])
window = QWidget()
layout = QGridLayout()

layout.addWidget(QLabel("Name"),0,0)
layout.addWidget(QLineEdit(),0,1)

layout.addWidget(QLabel("Age"),1,0)
layout.addWidget(QLineEdit(),1,1)

window.setLayout(layout)
window.setWindowTitle("My App!")
window.show()

app.exec()