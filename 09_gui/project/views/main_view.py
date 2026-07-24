from PyQt6.QtWidgets import *

class MainView(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self.layt = QVBoxLayout()
        
        self.input = QLineEdit()
        self.button = QPushButton("Add")
        self.listw = QListWidget()

        self.layt.addWidget(self.input)
        self.layt.addWidget(self.button)
        self.layt.addWidget(self.listw)

        self.setLayout(self.layt)