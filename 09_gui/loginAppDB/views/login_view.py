from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from PyQt6.QtWidgets import QWidget

class LoginView(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Login")

        layot = QVBoxLayout()

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        self.button = QPushButton("Login")
        self.status = QLabel("")

        layot.addWidget(self.username)
        layot.addWidget(self.password)
        layot.addWidget(self.button)
        layot.addWidget(self.status)

        self.setLayout(layot)