#import random
import uuid

class Medium:
    
    def __init__(self, title):
        self.title = title
        self.id = str(uuid.uuid4()) #str(random.randint(1000, 9999))
        self.ist_ausgeliehen = False
        self.rueckgabe_datum = None
    
    def __str__(self):
        return f"ID: {self.id} | {self.__class__.__name__} | \
        {"Ausgeliehen bis "+self.rueckgabe_datum if self.ist_ausgeliehen else "Verfügbar"}"
    