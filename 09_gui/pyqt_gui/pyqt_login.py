from PyQt6.QtWidgets import *

def check_login():
    if username.text() == "admin" and passwd.text() == "passwd":
        print("Access Granted!")
    else:
        print("Access denied!")


app = QApplication([])
window = QWidget()
layout = QGridLayout()

username = QLineEdit()
passwd = QLineEdit()
login_btn = QPushButton("Login")

login_btn.clicked.connect(check_login)

layout.addWidget(QLabel("Username:"),0,0)
layout.addWidget(username, 0, 1)

layout.addWidget(QLabel("Password:"),1,0)
layout.addWidget(passwd,1,1)

layout.addWidget(login_btn,2,1)



window.setLayout(layout)
window.setWindowTitle("Login")
window.show()
app.exec()