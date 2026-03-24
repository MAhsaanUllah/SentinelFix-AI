import sqlite3

def get_data(user_input):
    conn = sqlite3.connect('test.db')
    # Secure: Using parameterized query with placeholder
    query = "SELECT * FROM data WHERE id = ?"
    cursor = conn.execute(query, (user_input,))
    return cursor.fetchall()
