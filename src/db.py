import sqlite3

# def add_memo_column(conn):
#     c = conn.cursor()
#     c.execute("ALTER TABLE transactions ADD COLUMN memo TEXT DEFAULT ''") # Realized after, i dont need a default because i added a default value into the params of the function, but it will still work the same
#     conn.commit()

def create_connection():
    with sqlite3.connect("main.db") as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            amount_cents INTEGER,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            memo TEXT DEFAULT ''
        )
        """)

        return conn

def add_deposit(conn, amount_cents, memo=''):
    c = conn.cursor()
    c.execute("INSERT INTO transactions (type, amount_cents, memo) VALUES (?, ?, ?)", ("deposit", amount_cents, memo))
    conn.commit()

def add_withdrawal(conn, amount_cents, memo=''):
    c = conn.cursor()
    c.execute("INSERT INTO transactions (type, amount_cents, memo) VALUES (?, ?, ?)", ("withdrawal", amount_cents, memo))
    conn.commit()

def add_purchase(conn, amount_cents, memo=''):
    c = conn.cursor()
    c.execute("INSERT INTO transactions (type, amount_cents, memo) VALUES (?, ?, ?)", ("purchase", amount_cents, memo))
    conn.commit()

def get_balance_in_cents(conn):
    c = conn.cursor()

    c.execute("SELECT SUM(amount_cents) FROM transactions WHERE type='deposit'")
    deposits = c.fetchone()[0] or 0

    c.execute("SELECT SUM(amount_cents) FROM transactions WHERE type='withdrawal' OR type='purchase'")
    expenses = c.fetchone()[0] or 0

    total = deposits - expenses

    return total

def list_all_transactions(conn):
    c = conn.cursor()
    c.execute("SELECT * FROM transactions")
    return c.fetchall()
