# Logik+Events

class MainController:
    def __init__(self, view) -> None:
        self.view = view

        self.view.button.clicked.connect(self.add_task)
        self.view.input.returnPressed.connect(self.add_task)

    def add_task(self):
        text = self.view.input.text()
        if text:
            self.view.listw.addItem(text)
            self.view.input.clear()
    
    def delete_task(self):
        pass