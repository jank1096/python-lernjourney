import sqlite3

# Verbbindung erstellen
conn = sqlite3.connect("database.db")

cursor = conn.cursor()

# Tabelle erstellen
cursor.execute("""
CREATE TABLE IF NOT EXISTS user(
               id INTEGER PRIMARY KEY,
               name TEXT,
               age INTEGER
               )
""")

# Daten einfügen
for _ in range(5):
    name = input("Please enter the name: ")
    age = int(input(f"Please enter the age for {name}: "))

    cursor.execute("INSERT INTO user(name,age) VALUES(?,?)",(name,age))


# Save chnages / Änderungen speichern
conn.commit()

# Daten abfragen
cursor.execute("SELECT * FROM user")
result = cursor.fetchall()

for line in result:
    print(line)

# Verbindung schließen
conn.close()
