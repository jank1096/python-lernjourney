import sqlite3

conn = sqlite3.connect("student.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
age INTEGER,
city TEXT
)
""")

# cursor.execute("""
# INSERT INTO student (name, age, city) VALUES(?,?,?)""", ("anonym",32,"Cologne"))

# cursor.execute("""
# INSERT INTO student (name, age, city) VALUES(?,?,?)""", ("anonym",35,"Sfax"))

cursor.execute("SELECT * FROM student")

data = cursor.fetchall()

for line in data:
    print(line)

conn.commit()
conn.close()