import sqlite3


with sqlite3.connect("warehouse.db") as connect:


#connect = sqlite3.connect("warehouse.db")
    cursor = connect.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS kunden(
                name TEXT,
                age INTEGER,
                email TEXT
                )
    ''')

    for _ in range(3):
        name = input("Enter a name: ")
        age = int(input(f"Enter the age of {name}: "))
        email = input(f"Enter the email from {name}: ")

        cursor.execute("INSERT INTO kunden(name,age,email) VALUES (?,?,?)",(name,age,email))
    #connect.commit()

    cursor.execute("SELECT * FROM kunden")
    all_customers = cursor.fetchall()

    print(f"My customers: {all_customers}")

    #connect.close()