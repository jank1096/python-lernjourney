import sqlite3

conn = sqlite3.connect("Verkaufsdatenbank.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Kunden(
KundenID INTEGER PRIMARY KEY AUTOINCREMENT,
Name TEXT NOT NULL,
Stadt TEXT
)
""")

names = ["Ali","anonym","anonym","anonym","Jannah"]
stadten = ["Berlin","Hamburg","Köln","Düsseldorf","Leverkusen"]

for name, stadt in zip(names,stadten):

    cursor.execute("""
    INSERT INTO Kunden (Name, Stadt) VALUES(?,?)""", (name,stadt))


cursor.execute("""
CREATE TABLE IF NOT EXISTS Produkte(
ProduktID INTEGER PRIMARY KEY AUTOINCREMENT,
Produkt TEXT NOT NULL,
Preis INTEGER
)
""")

produkte = ["Lapto","Maus","Monitor","Tastatur","Grafikkarte"]
preise = [1299,10,180,40,659]

for produkt, preis in zip(produkte,preise):

    cursor.execute("""
    INSERT INTO Produkte (Produkt, Preis) VALUES(?,?)""", (produkt,preis))


cursor.execute("""
CREATE TABLE IF NOT EXISTS Bestellungen(
BestellungID INTEGER PRIMARY KEY AUTOINCREMENT,
KundenID INTEGER,
ProduktID INTEGER,
Menge INTEGER
)
""")

kundenid = [1,1,2,3,2,4]
produkteid = [1,2,4,3,2,5]
mengen = [1,3,2,3,1,5]

for kundeid, produktid, menge in zip(kundenid,produkteid,mengen):

    cursor.execute("""
    INSERT INTO Bestellungen (KundenID, ProduktID, Menge) VALUES(?,?,?)""", (kundeid, produktid, menge))




# # cursor.execute("""
# # INSERT INTO student (name, age, city) VALUES(?,?,?)""", ("anonym",35,"Sfax"))

# cursor.execute("SELECT * FROM student")

# data = cursor.fetchall()

# for line in data:
#     print(line)

conn.commit()
conn.close()