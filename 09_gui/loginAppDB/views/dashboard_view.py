from PyQt6.QtWidgets import *

class DashboardView(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Dashboard")

        layot = QVBoxLayout()

        self.label = QLabel("Welcome!")
        self.logout_btn = QPushButton("Logout")

        layot.addWidget(self.label)
        layot.addWidget(self.logout_btn)

        self.setLayout(layot)