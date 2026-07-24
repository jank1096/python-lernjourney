Titel = "Die Matrix"
Jahr = 1999
Genre = "Science-Fiction"

film_a = (Titel, Jahr, Genre)

print(film_a[0])

filmsammlung = [film_a, ("Der Pate", 1972, "Drama"),("Inception", 2010, "Science-Fiction")]
print(filmsammlung[1][2])

filmsammlung.insert(1,("Gladiator", 2000, "Krieg"))
print(filmsammlung)
print(type(filmsammlung))
print(filmsammlung[0][1])

film_a[1] = 2030    #TypeError => Tuple unveränderlich!