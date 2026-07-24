import sqlite3


with sqlite3.connect("database.db") as conn:

    cursor = conn.cursor()

    search_name = "Jan" 
    new_age = 28
    cursor.execute("""
            UPDATE user
            SET age = ?
            WHERE name = ?

    """, (new_age, search_name) )

    data = [
        (32, "anonym"),
        (36, "Abdul"),
        (30, "Mieko")
    ]

    cursor.executemany("UPDATE user SET age = ? WHERE name= ?",data)


    print(cursor.rowcount)

    cursor.execute("SELECT * FROM user")
    result = cursor.fetchall()

    for line in result:
        print(line)
