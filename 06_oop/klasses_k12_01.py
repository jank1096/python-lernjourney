# Klassen -> Baupläne, Blueprints
# Instanz -> fertige Produkt aus Bauplan

class Auto:
    counter = 0
    anzahlraeder = 4 # Klassenvariable
    def __init__(self, marke:str, modell:str, baujahr:int, farbe:str, motor:str):
        self.__marke = marke # _ protected , __ private 
        self._modell = modell # Instanzvariable
        self.__baujahr = baujahr
        self.farbe = farbe
        self.motor = motor
        self.anzahlraeder = Auto.anzahlraeder
        Auto.counter +=1
    
    def setBaujahr(self, baujahr:int) -> None:
        self.__baujahr = baujahr

    def getBaujahr(self) -> int:
        return self.__baujahr
    
    def getMarke(self)-> None:
        return self.__marke
    
    @property
    def modell(self)-> str: #Getter obj.modell
        return self._modell
    
    @modell.setter
    def modell(self, newModell) -> None: # Setter obj.modell = "A3"
        self._modell = newModell

    def __str__(self): # for users
        return f"Auto: {self.__marke} {self._modell} in {self.farbe} mit {self.motor} motor"

    def __repr__(self): # for developers
        return f"Auto mit repr!"


audi_a6_black = Auto("Audi","A6",2009,"Black","Diesel 2.7 TDI")

audi_a4_blue = Auto("Audi","A4",2010,"Blue","Diesel 2.4 TDI")

audi_q3_yellow = Auto("Audi","Q3",2014,"Yellow","Diesel 2.0 TDI")

bmw_3_green = Auto("BMW","320d",2004,"Green","Diesel 2.0")


audi_a6_black.__marke = "Mercedes"

print(audi_a6_black.getMarke())
print(audi_a6_black.__dict__)

print(bmw_3_green.modell )
bmw_3_green.modell = "330d"
print(bmw_3_green.modell )

print(bmw_3_green)
print(str(bmw_3_green))

print(repr(bmw_3_green))

