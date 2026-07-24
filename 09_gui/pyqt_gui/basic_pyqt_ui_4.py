from PyQt6.QtWidgets import *



app = QApplication([])
window = QMainWindow()
window.setWindowTitle("QMainWindow with Tabs")
window.resize(500,400)

#Tabs
tabs = QTabWidget()

tab1 = QWidget()
tab1_layout = QVBoxLayout()
tab1_layout.addWidget(QLabel("This is Tab 1"))
tab1.setLayout(tab1_layout)

tab2 = QWidget()
tab2_layout = QVBoxLayout()
tab2_layout.addWidget(QLabel("This is Tab 2"))
tab2.setLayout(tab2_layout)

tabs.addTab(tab1, "Dashboard")
tabs.addTab(tab2,"Settings")

window.setCentralWidget(tabs)

window.statusBar().showMessage("Ready.")

window.show()
app.exec()