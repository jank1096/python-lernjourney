from lampe import SmartLampe
from klimaanlage import Klimaanlage

lampe = SmartLampe("Wohnzimmerlicht", 10, 80)
klima = Klimaanlage("Schlafzimmer-Klima", 2000)

lampe.schalte_an()
klima.schalte_an()
klima.ziel_temperatur = 16

print(lampe)
print(klima)

lampe.schalte_aus()
print(lampe)

print(SmartLampe.anzahl_geraete)
print(klima.anzahl_geraete)