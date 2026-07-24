class Device:
    def turn_on(self):
        print("This device was turend on")

class Radio(Device):
    pass

class ProtableRadio(Device):
    def turn_on(self):
        print("ProtableRadio : turned on")
    
class DVDPlayer(Device):
    def turn_on(self):
        print("DVDPlayer: turned on.")

device = Device()
radio = Radio()
pRadio = ProtableRadio()
dvdP = DVDPlayer()

# Polymorphisim, inheritance !
for element in (device, radio, pRadio, dvdP):
    element.turn_on()