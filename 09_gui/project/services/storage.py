import json

def save(tasks):
    with open("tasks.json","w") as file:
        json.dump(tasks,file)