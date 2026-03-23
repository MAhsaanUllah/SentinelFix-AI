import sqlite3

def get_data(user_input):
    conn = sqlite3.connect('test.db')
    # Vulnerable to SQL Injection
    query = "SELECT * FROM data WHERE id = " + user_input
    conn.execute(query)