number = 10
print(number + 8)

print(number.__add__(9))

class Person:
    def __init__(self, weight, age, salary):
        self.weight = weight
        self.age = age
        self.salary = salary

    def __add__(self, other): # +
        return f"Personen weight: {self.weight + other.weight}"
    
    def __mul__(self, other):# *
        return self.salary - other.salary
    
    def __sub__(self, other): # -
        pass
    def __floordiv__(self, other): # //
        pass

    def __mod__(self, other): # %
        pass
    
    def __pow__(self, other): # **
        pass

    # vergleich methoden
    def __eq__(self, value):
        pass
    def __ne__(self, value):
        pass
    def __lt__(self, other):
        pass
    def __gt__(self, other):
        pass
    def __le__(self, other):
        pass
    def __ge__(self, other):
        pass


p1 = Person(70, 25, 3000)
p2 = Person(50, 20, 2700)

print(p1+p2)
print(p1 * p2)
