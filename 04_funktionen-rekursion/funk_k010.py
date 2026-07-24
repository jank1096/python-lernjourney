# Prozedure
def function_name_1():
    variable = 5 + 9
    
    print(variable)

def function_name_2 (par1, par2):
    print( par1 * par2)



# Funktionen

def function_name_1():
    variable = 5 + 9
    
    return variable

def function_name_2 (par1, par2):
    return par1 * par2


print("Hi")

# Methoden : OOP/ Klassen
 # Prozedure und Funktionen die zu einem betimmten "Objekt" gehören


def sayHello(name):
    print(f"Hello there,",name)


sayHello("anonym")

def sayHelloFunc(name:str) -> str:
    return f"Hello there, {name}"

# myVar = sayHelloFunc("Ali")
# print(myVar)

print(sayHelloFunc("Ali"))

# Local and Globaal Variables

def calculate_x():
    y = 5
    z = 9
    x = (y*z)**2
    print(x)

y = 10

calculate_x()

print(y)

#print(x)

def calculate_y():
    global y
    y = y + 7
    print(y)

y = 5
calculate_y()

print(y)

x = 1
x = x + 1 # x += 1  
print(x)


def calculate_b(b):
    print(b)
    b = b + 7
    print(b)

print("-"*30)

b = 3
calculate_b(b)
print(b)


def calculate_zahlen(a,b,c,d=0,f=-1):
    print(a,b,c,d,f)

calculate_zahlen(5,3,7)

calculate_zahlen(1,2,3,4,5)

def login(username, passwort, ubikey=False):
    if ubikey : 
        print("Login successfully")
    else:
        if username == "admin" and passwort == "passwd":
            print("Login successfully")
        else:
            print("Login denied!")


login("user","mypass",True)

print("-"*30)
def calculate_sum(n,m,*a): # *args , **kwargs
    print(n,m)
    print(sum(a))


calculate_sum(2,3,4,5,6,7,4,5,3,2,1,3,4,4,5,6,7,5,4,3,3,3,5,5,3,3)

def erstelle_profil(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

#name = input("Enter your name: ")
erstelle_profil(Name = "name", age = 35, city = "Cologne")

def super_function(age,name, *args, **kwargs):
    print(f"Hello {name}")
    print(age)
    print(f"Zusatz-Infos (args): {args}")
    print(f"Enistellungen (kwargs): {kwargs}")

super_function(30,"Maria", 1,2,3, Status="Online", Level=5)

login(passwort="passwd",username="admin")

login("passwd","admin")


def neue_kunde_anmelden(name,surname, /,age,city):
    print(name,surname,age,city)


neue_kunde_anmelden("Alena","Prediger",30,"Köln")
neue_kunde_anmelden("alex","Müller",city ="cologne",age=20)

def myFunc(p1, p2, *args,name="Max",**kwargs):
    print(p1,p2,args,name,kwargs)

myFunc(3,5,2,3,4,5,name="Ali",age=40,city="cologne")

