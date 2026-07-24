from klimaanlage import Klimaanlage
from smart_lampe import SmartLampe

lampe = SmartLampe("Stehlampe", 10, 80)
klima = Klimaanlage("AC-Wohnzimmer", 1000)

lampe.schalte_an()
klima.schalte_an()

klima.setze_temperatur(16)

print(lampe)
print(klima)

lampe.schalte_aus()
print(lampe)

print(SmartLampe.anzahl_geraete)

print(klima.anzahl_geraete)