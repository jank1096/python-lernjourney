class Geraet:
    anzahl_geraete = 0
    def __init__(self,name, stromverbrauch):
        self.name = name
        self._stromverbrauch = stromverbrauch
        self.__status = False
        
        Geraet.anzahl_geraete +=1

    def schalte_an(self):
        self.__status = True

    def schalte_aus(self):
        self.__status = False


    def __str__(self):

        return(f"Das Gerät: {self.name} hat einen Verbrauch von {self._stromverbrauch} Watt und ist {'AN' if self.__status else 'AUS'}.")
    