from PyQt6.QtWidgets import *
from PyQt6.QtCore import QDate,Qt

def selected_date(date):
    print(f"Selected Date {date.toString('dd-MM-yyyy')}")

app = QApplication([])
window = QWidget()
layout = QGridLayout()

#QCalenderWidget
cal = QCalendarWidget()
cal.setMinimumDate(QDate(2020,1,1))
cal.setMaximumDate(QDate(2027,5,20))
cal.setFirstDayOfWeek(Qt.DayOfWeek.Monday)
cal.clicked.connect(selected_date)


layout.addWidget(cal)

window.setLayout(layout)
window.show()
app.exec()