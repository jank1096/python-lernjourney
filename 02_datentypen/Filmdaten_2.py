#1
film_a = ("Matrix",1999,"SC-FI")

#2
print(film_a[0])

#3
film_b = ("Der Pate",1972,"Drama")
film_c = ("Inception",2010,"SC-FI")

filmsammlung = [film_a,film_b,film_c]

print(filmsammlung)

#4

film_neu = ("Interstellae",2014,"SC-FI")
filmsammlung.insert(1,film_neu)

print(filmsammlung)

#5
#Tuples sind unveränderbar. Wenn man es trotzdem ändern möchte, sollte man die Tuple in eine Liste umwandeln.