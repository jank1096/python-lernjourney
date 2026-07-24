class AltersFehler(Exception):
    def __init__(self, alter, message="Alter ist ungültig"):
        self.alter = alter
        self.message = message
        super().__init__(self.message)
    
    def __str__(self):
        return f"{self.message}: {self.alter} (Muss zwischen 0 und 120 sein)"
    

try:
    alter = int(input("Gib dein Alter ein:"))
    if alter < 0:
        raise AltersFehler(alter, "Eingabefehler")
except AltersFehler as e:
    print(f"Fehler abgefangen: {e}")