
class MeinEigenerFehler(Exception):
    pass


alter = int(input("Gib dein Alter ein:"))

if alter < 0:
    raise MeinEigenerFehler("Das Alter kann nicht negative sein!")

print(f"Du bist {alter} Jahre alt!")