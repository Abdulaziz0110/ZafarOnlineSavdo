import sqlite3

DB_NAME = "data/shop.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        price INTEGER NOT NULL,
        active INTEGER DEFAULT 1
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER,
        fullname TEXT,
        phone TEXT,
        address TEXT,
        btc_branch TEXT,
        product_id INTEGER,
        quantity INTEGER,
        payment_status TEXT,
        payment_image TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_product(name, description, price):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO products(name, description, price)
        VALUES(?,?,?)
        """,
        (name, description, price)
    )

    conn.commit()
    conn.close()


def get_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id,name,price
    FROM products
    WHERE active=1
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data
