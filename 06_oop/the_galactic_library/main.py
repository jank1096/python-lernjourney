from biblio import Bibliothek
from buch import Buch
from magazin import Magazin

meine_bib = Bibliothek()

meine_bib.medium_hinzufuegen(Buch("Python Basics", "Michael K.", 400))
meine_bib.medium_hinzufuegen(Magazin("Tech World", "2018/05"))
meine_bib.medium_hinzufuegen(Buch("KI Heute", "B. Schmidt", 260))


while True:
    print("\n The Galactic Library")
    print("(1) Buch hinzufügen, (2) Ausleihen, (3) Inventar listen, (4) Beenden")

    wahl = input("Deine Wahl: ")

    if wahl == "1":
        b_title = input("Gib bitte das Buch Title ein: ")
        b_author = input("Gib bitte der Author ein: ")
        b_seiten = int(input("Gib bitte die Sitenanzahl ein:"))
        meine_bib.medium_hinzufuegen(Buch(b_title, b_author, b_seiten))
    elif wahl == "2":
        m_id = input("Gib die ID des Buches ein: ")
        meine_bib.ausleihen(m_id)
    elif wahl == "3":
        meine_bib.zeige_inventar()
    elif wahl == "4":
        print("Tschüß")
        break
    else:
        print("Ungültige Eingabe.")