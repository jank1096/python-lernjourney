from PyQt6.QtWidgets import *



app = QApplication([])
window = QWidget()
layout = QGridLayout()
window.resize(500,400)

# QMessageBox
QMessageBox.information(window, "Info","Operation is Successfully!")
#QMessageBox.warning()
#QMessageBox.critical()
#QMessageBox.question()

msg = QMessageBox()
msg.setWindowTitle("My Seetings")
msg.setIcon(QMessageBox.Icon.Warning)
msg.setText("An error occurred while opening the App")
msg.setInformativeText("Would you like to retry to open it?")
msg.setDetailedText("Error 0x80238487\nPermision denied:/var")

msg.setStandardButtons(
    QMessageBox.StandardButton.Retry |
    QMessageBox.StandardButton.Save |
    QMessageBox.StandardButton.Cancel
)

result = msg.exec()

if result == QMessageBox.StandardButton.Retry:
    print("Retrying ......")
elif result == QMessageBox.StandardButton.Save:
    print("Saving ......")
else:
    print("Cancelled.")

window.setLayout(layout)
window.show()
app.exec()