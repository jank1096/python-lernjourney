from PyQt6.QtWidgets import *



app = QApplication([])
window = QWidget()
layout = QGridLayout()
window.resize(500,400)

#QFileDialog
# file_path,_=QFileDialog.getOpenFileName(window, "Open Text File","","Text File (*.txt);;Python Files (*.py);; All Files (*)")

# if file_path:
#     print(f"User selected: {file_path}")

file_path,_=QFileDialog.getSaveFileName(window, "Save As","untitled.txt","Text File (*.txt)")

if file_path:
    with open(file_path, "w") as f:
        f.write("Hello World")



window.setLayout(layout)
window.show()
app.exec()