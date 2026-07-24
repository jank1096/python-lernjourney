from geraete import Geraet

class Klimaanlage(Geraet):
    def __init__(self, name, stromverbrauch, ziel_temperatur = 22):
        super().__init__(name, stromverbrauch)
        self.__ziel_temperatur = ziel_temperatur

    def setze_temperatur(self, grad):
        if grad < 18:
            print("Achtung- 18° C ist die Mindesttemperatur!!")
            self.__ziel_temperatur = 18
        else:
            self.__ziel_temperatur = grad
            print(f"Die Temperatur wurde auf {self.__ziel_temperatur} gesetzt.")

    def __str__(self):
        
        return super().__str__()+ f" und die Zieltemperatur wurde auf {self.__ziel_temperatur} gesetzt."