# class methoden

class Robot:
    counter = 0 # class attribute - Klassen variable

    def __init__(self, name):
        self.name = name
        #Robot.counter +=1
        Robot.update_counter()

    @classmethod
    def update_counter(cls):
        cls.counter +=1
        print(f"Totoal counter : {cls.counter}")
    
    @staticmethod
    def add(x,y):
        return x+y

r1 = Robot("XH-003")
r2 = Robot("Optimus-001-Musk")

print(Robot.add(5,9))