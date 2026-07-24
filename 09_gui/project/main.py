from PyQt6.QtWidgets import QApplication
from views.main_view import MainView
from controllers.main_controller import MainController

app = QApplication([])

view = MainView()

controller = MainController(view)

view.show()
app.exec()