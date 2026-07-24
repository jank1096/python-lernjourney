import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="DEIN_PASSWORT",
    database="new_db"
)

cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS user(
               id INT AUTO_INCREMENT PRIMARY KEY,
               name VARCHAR(255),
               age INT
               )
''')

cursor.execute("INSERT INTO user (name, age) VALUES (%s, %s)",("ALena",38))
conn.commit()

cursor.execute("SELECT * FROM user")
result = cursor.fetchall()

for line in result:
    print(line)

conn.close()