from classen.classen_k12_01 import Person

class Mitarbeiter(Person):
    
    def __init__(self, name, age, sex, abteilung):
        super().__init__(name, age, sex)
        self.__abteilung = abteilung
    
    def getAbteilung(self) -> str:
        return self.__abteilung
    
    def __str__(self):
        return super().__str__() + f", and he/she works in {self.__abteilung}"


if __name__ == "__main__":
    m = Mitarbeiter("Sami",25,"Male","IT")

    print(m)

    p = Person("anonym",24,"Male")