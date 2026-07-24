from PyQt6.QtWidgets import *



app = QApplication([])
window = QWidget()
layout = QGridLayout()
window.resize(500,400)

#QTableWidget
table = QTableWidget(3,4)

table.setHorizontalHeaderLabels(["ID","Name","Age","City"])

table.setItem(0,0,QTableWidgetItem("101"))
table.setItem(0,1,QTableWidgetItem("anonym"))
table.setItem(0,2,QTableWidgetItem("28"))
table.setItem(0,3,QTableWidgetItem("Cologne"))

table.setItem(1,0,QTableWidgetItem("102"))
table.setItem(1,1,QTableWidgetItem("Jan"))
table.setItem(1,2,QTableWidgetItem("30"))
table.setItem(1,3,QTableWidgetItem("Dusseldorf"))

table.setItem(2,0,QTableWidgetItem("103"))
table.setItem(2,1,QTableWidgetItem("anonym"))
table.setItem(2,2,QTableWidgetItem("33"))
table.setItem(2,3,QTableWidgetItem("Duisburg"))

layout.addWidget(table)


window.setLayout(layout)
window.show()
app.exec()