from .buch import Buch
from .medium_exception import MediumNichtVerfuegbarError
from datetime import datetime, timedelta


class Bibliothek:
    
    def __init__(self):
        self.inventar = {}
        self.ausleihen_verlauf = []
        self.authoren = set()
    
    def medium_hinzufuegen(self, medium):
        self.inventar[medium.id] = medium
        if isinstance(medium, Buch):
            self.authoren.add(medium.author)
    
    def ausleihen(self, medium_id):
        try:
            medium = self.inventar.get(medium_id)

            if not medium:
                print("Fehler: Medium existiert nicht!")
                return
            if medium.ist_ausgeliehen:
                raise MediumNichtVerfuegbarError(f"{medium.title} ist bereits weg!")
            
            medium.ist_ausgeliehen = True

            frist = datetime.now() + timedelta(days=14)
            medium.rueckgabe_datum = frist.strftime("%d.%m.%Y")

            self.ausleihen_verlauf.append((medium.title, medium.rueckgabe_datum))
            print(f"Erfolgreich geliehen! Bitte zurückgeben bis: {medium.rueckgabe_datum}")

        except MediumNichtVerfuegbarError as e:
            print(f"Hinweis: {e}")
    
    def suche_medium(self, suchbegriff):

        ergebnis = list(filter(lambda m: suchbegriff.lower() in m.title.lower(), self.inventar.values()))
        return ergebnis
    
    def zeige_inventar(self):
        for medium in self.inventar.values():
            print(medium)

