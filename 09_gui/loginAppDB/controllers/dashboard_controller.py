class DashboardController:
    def __init__(self,view) -> None:
        self.view = view

        self.view.logout_btn.clicked.connect(self.logout)

    def logout(self):
        self.view.close()