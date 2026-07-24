
#Copyleft: 01.04.2026
#license:
#Author: Sagar Jalili



film_a=("Die Matrix",1999, "Science-Fiction")
print(film_a)
print("-"*40)
print(film_a[0])
print("-"*40)
filmsammlung=[film_a,("Der Pate",1972,"Drama"),("Inception",2010,"Science-Fiction")]
filmsammlung.insert(1,("The Truman Show",1998,"Komödie"))
print(filmsammlung)
print("-"*40)

#filmsammlung[0][1]=2000
#print(filmsammlung)# beim RUN erscheint die Fehlermeldung: 
                   #TypeError: 'tuple' object does not support item assignment:
                   #Ein Tuple ist unveränderlich
#Lösung:
a=list(film_a)
a[1]=2000
film_a=tuple(a)
filmsammlung[0]=film_a
print(filmsammlung)