import sqlite3

def create_connection():
    with sqlite3.connect("main.db") as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            amount_cents INTEGER,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """)

        return conn


def add_deposit(conn, amount_cents):
    c = conn.cursor()
    c.execute("INSERT INTO transactions (type, amount_cents) VALUES (?, ?)", ("deposit", amount_cents))
    conn.commit()

def get_balance_in_cents(conn):
    c = conn.cursor()
    c.execute("SELECT SUM(amount_cents) FROM transactions WHERE type='deposit'")
    deposits = c.fetchone()[0]
    total = deposits

    return total
