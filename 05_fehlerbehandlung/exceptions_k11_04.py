# Eigene Fehler auslösen (raise)

alter = int(input("Gib dein Alter ein:"))

if alter < 0:
    raise ValueError("Das Alter kann nicht negativ sein!")

print(f"Du bist {alter} Jahre alt!")

