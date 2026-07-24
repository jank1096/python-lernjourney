from abc import ABC, abstractmethod

class Fahrzeug(ABC):
    def __init__(self, marke, modell):
        self.marke = marke
        self.modell = modell

    @abstractmethod
    def hupen(self):
        pass
    
    def beschreibung(self):
        return f"Die ist ein {self.marke} {self.modell}"

class PKW(Fahrzeug):
    def hupen(self):
        return "Beep Beep!"

class Transporter(Fahrzeug):
    def hupen(self):
        return "BROOOÖÖÖHH!"

#pkw1 = Fahrzeug("Audi","A3")

pkw2 = PKW("Audi","A6")
print(pkw2.hupen())

print(pkw2.beschreibung())