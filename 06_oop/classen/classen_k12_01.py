class Person:
    counter:int = 0 # Class variable

    def __init__(self, name:str, age:int, sex:str):
        self.__name:str = name  # private, stark privatisiert  
        self.age:int = age      # public
        self.sex:str = sex      # public
        self._isAlive:bool = True # Protected , private
        Person.counter += 1
    
    def setName (self, newName:str):
        self.__name = newName
    
    def getName(self) -> str:
        return self.__name

    def getIsAlive(self) -> bool:
        return self._isAlive
    
    def setIsAlive(self, isAlive:bool):
        self._isAlive = isAlive
    
    # def __del__(self):
    #     print(f"{self.name} is being deleted")
    
    def __str__(self):
        return f"This Person {self.__name} is {self.age} years old, and he/she is a {self.sex}"
    
print(__name__)
if __name__ == "__main__":
        
    p:Person = Person("Maria",29,"Female")

    p2 = Person("anonym",20,"Male")
    p3 = Person("Sasha",45,"Male")

    p2.__name = "Ali"
    p2.setName("Ali")

    print(p2)

    print(p.getName())

    p.setName("anonym")

    print(p.getName())

    print(p.counter)
    print(Person.counter)

    #del p
