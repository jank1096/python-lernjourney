import bcrypt
from services.database import get_connection

class UserModel:

    @staticmethod
    def login(username, password):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))

        user = cursor.fetchone()
        conn.close()

        return user
    
    @staticmethod
    def login_hashed(username, password):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT password FROM users WHERE username=?",(username,))

        result = cursor.fetchone()

        conn.close()
        if result:
            stored_hash = result[0]

            if bcrypt.checkpw(password.encode(), stored_hash):
                return True
        return False