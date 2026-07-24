class TaskModel:
    def __init__(self) -> None:
        self.tasks = []

    def add(self, task):
        self.tasks.append(task)
    
    def get_all(self):
        return self.tasks