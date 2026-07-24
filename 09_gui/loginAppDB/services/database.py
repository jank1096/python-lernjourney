import sqlite3
import bcrypt

DB_NAME = "app.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   username TEXT UNIQUE,
                   password TEXT
                   )
    """)

    #create demo user
    cursor.execute("INSERT OR IGNORE INTO users(username, password) VALUES(?,?)",("admin","passwd"))

    conn.commit()
    conn.close()

def add_new_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    hashed_pass = bcrypt.hashpw(password.encode(),bcrypt.gensalt())

    cursor.execute("INSERT INTO users(username, password) VALUES(?,?)",(username,hashed_pass))

    conn.commit()
    conn.close()
