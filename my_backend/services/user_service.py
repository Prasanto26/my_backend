class UserService:
    def __init__(self, mysql):
        self.mysql = mysql

    def fetch_all_users(self):
        cursor = self.mysql.connection.cursor()
        cursor.execute("SELECT id, name, email FROM users")
        rows = cursor.fetchall()
        cursor.close()
        users = [{"id": row[0], "name": row[1], "email": row[2]} for row in rows]
        return users

    def fetch_user(self, user_id):
        cursor = self.mysql.connection.cursor()
        cursor.execute("SELECT id, name, email FROM users WHERE id = %s", (user_id,))
        row = cursor.fetchone()
        cursor.close()
        if not row:
            return None
        return {"id": row[0], "name": row[1], "email": row[2]}

    def add_user(self, data):
        if not data.get("name"):
            raise ValueError("name is required")
        if not data.get("email"):
            raise ValueError("email is required")
        if not data.get("password"):
            raise ValueError("password is required")
        if "@" not in data["email"]:
            raise ValueError("Invalid email format")
        cursor = self.mysql.connection.cursor()
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (data["name"], data["email"], data["password"])
        )
        self.mysql.connection.commit()
        cursor.close()
        return {"message": "User created successfully"}

    def update_user(self, user_id, data):
        existing = self.fetch_user(user_id)
        if not existing:
            raise ValueError("User not found")
        cursor = self.mysql.connection.cursor()
        cursor.execute(
            "UPDATE users SET name = %s, email = %s WHERE id = %s",
            (data["name"], data["email"], user_id)
        )
        self.mysql.connection.commit()
        cursor.close()
        return {"message": "User updated successfully"}

    def remove_user(self, user_id):
        existing = self.fetch_user(user_id)
        if not existing:
            raise ValueError("User not found")
        cursor = self.mysql.connection.cursor()
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        self.mysql.connection.commit()
        cursor.close()
        return {"message": "User deleted successfully"}