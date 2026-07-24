# .format()

name = "Lina"
age = 18

print("Hallo, mein Name ist {} und ich bin {} Jahre alt.".format(name,age))

print("{1} ist älter als {0}".format("Ali","Salma"))

print("{0} {0} {0}!".format("Stopp"))

print("Hex: {:#x}".format(255))

print("Person daten: {name} ist {alter} Jahre alt".format(name="anonym", alter = 20))

person = {"name":"Max", "alter":15}
point_a=( 20,10)
point_b=( 15,30)

print("Name: {p[name]}".format(p=person))
print("X-Koordinate: {0[0]} , {1[1]}".format(point_a, point_b))

