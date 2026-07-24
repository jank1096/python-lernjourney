from geraete import Geraet

class Klimaanlage(Geraet):
    def __init__(self, name, stromverbrauch, ziel_temperatur=22):
        super().__init__(name, stromverbrauch)
        self._ziel_temperatur = ziel_temperatur

    def get_ziel_temperatur(self):
        return self._ziel_temperatur

    def set_ziel_temperatur(self, wert):
        if wert < 18:
            print(f"Warnung: {wert}°C ist sehr niedrig eingestellt!")
        self._ziel_temperatur = wert

    def __str__(self):
        return f"{super().__str__()} | Ziel-Temp: {self.get_ziel_temperatur()}°C"