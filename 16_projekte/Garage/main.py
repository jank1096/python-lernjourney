from parking_garage import ParkingGarage
from wagen import Wagen

garage = ParkingGarage(2,4)

garage.printStatus()

auto1 = Wagen("K-AA1101", "Car")
moto1 = Wagen("K-A01", "Motorrad")
auto2 = Wagen("K-AA1102", "Car")
moto2 = Wagen("K-NG01", "Motorrad")

garage.parkWagen(auto1)
garage.parkWagen(moto1)
garage.parkWagen(auto2)

garage.removeWagen(moto2.getLicensePlate())
garage.removeWagen(moto1.getLicensePlate())
garage.parkWagen(moto2)

garage.printStatus()
