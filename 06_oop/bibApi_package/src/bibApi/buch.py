from .medium import Medium

class Buch(Medium):
    
    def __init__(self, title, author, seitenanzahl):
        super().__init__(title)
        self.author = author
        self.seitenanzahl = seitenanzahl