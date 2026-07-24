from geraete import Geraet

class SmartLampe(Geraet):
    def __init__(self, name, stromverbrauch, helligkeit=50):
        super().__init__(name, stromverbrauch)
        self.helligkeit = helligkeit

    def schalte_aus(self):
        super().schalte_aus()
        self.helligkeit = 0

    def __str__(self):
        basis_info = super().__str__()
        return f"{basis_info} | Helligkeit: {self.helligkeit}%"