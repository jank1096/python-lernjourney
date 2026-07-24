from PyQt6.QtWidgets import QApplication
from views.login_view import LoginView
from controllers.login_controller import LoginController
from services.database import init_db

init_db()

app = QApplication([])

login_view = LoginView()
login_controller = LoginController(login_view)

login_view.show()

app.exec()