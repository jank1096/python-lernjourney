from .medium import Medium

class Magazin(Medium):

    def __init__(self, title, ausgabe_nummer):
        super().__init__(title)
        self.ausgabe_nummer = ausgabe_nummer
        