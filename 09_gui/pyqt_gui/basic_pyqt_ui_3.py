from PyQt6.QtWidgets import *



app = QApplication([])
second_window = QWidget()
window = QMainWindow()
window.setCentralWidget(second_window)
layout = QGridLayout()

#QDialog
dialog = QDialog()
dialog.exec()


window.setLayout(layout)
window.show()
app.exec()