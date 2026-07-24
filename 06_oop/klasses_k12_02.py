# Dataclasses

from dataclasses import dataclass,field

@dataclass#(frozen=True)
class Person:
    id : int
    name : str
    age : int
    address : list
    alive :bool = field(init=False)

    def __post_init__(self):
        self.alive = True

@dataclass
class Auto:
    marke : str
    modell : str
    baujahr : int
    motor : str

anonym = Person(2837, "anonym",22,["Straße",5,51107,"Köln"])
#anonym.gamer = True
print(anonym)
print(anonym.__dict__)


# Vererbung

class Tier:
    pass

class Hund(Tier):
    pass

class Katze:
    pass

ballo = Hund()

print(isinstance(ballo, Hund)) # True
print(isinstance(ballo, Tier)) # True

bella = Katze()
print(isinstance(bella, Katze)) # True
print(isinstance(bella,Tier)) # False