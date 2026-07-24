from models.user_model import UserModel
from views.dashboard_view import DashboardView
from controllers.dashboard_controller import DashboardController

class LoginController:
    def __init__(self,view) -> None:
        self.view = view

        self.view.button.clicked.connect(self.handle_login)

    def handle_login(self):
        username = self.view.username.text()
        password = self.view.password.text()

        user = UserModel.login(username, password)

        if user:
            self.view.close()

            self.dashboard = DashboardView()
            self.dashboard_controller = DashboardController(self.dashboard)

            self.dashboard.show()
        else:
            self.view.status.setText("Login Error!")