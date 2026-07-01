import sqlite3
import os

DB_NAME = "data/shop.db"


def get_connection():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # ==========================
    # PRODUCTS
    # ==========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        ai_description TEXT,
        price INTEGER NOT NULL,
        image TEXT,
        active INTEGER DEFAULT 1
    )
    """)

    # ==========================
    # ORDERS
    # ==========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER,
        fullname TEXT,
        phone TEXT,
        address TEXT,
        btc_branch TEXT,
        product_id INTEGER,
        quantity INTEGER DEFAULT 1,
        payment_status TEXT DEFAULT 'pending',
        payment_image TEXT,
        order_status TEXT DEFAULT 'new',
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# ==========================================
# PRODUCT FUNCTIONS
# ==========================================

def add_product(name, description, ai_description, price, image):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO products(
        name,
        description,
        ai_description,
        price,
        image
    )
    VALUES(?,?,?,?,?)
    """, (
        name,
        description,
        ai_description,
        price,
        image
    ))

    conn.commit()
    conn.close()


def get_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        price,
        image
    FROM products
    WHERE active=1
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        description,
        ai_description,
        price,
        image
    FROM products
    WHERE id=?
    """, (product_id,))

    data = cursor.fetchone()

    conn.close()

    return data


def update_price(product_id, new_price):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE products
    SET price=?
    WHERE id=?
    """, (
        new_price,
        product_id
    ))

    conn.commit()
    conn.close()


def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE products
    SET active=0
    WHERE id=?
    """, (product_id,))

    conn.commit()
    conn.close()


# ==========================================
# ORDER FUNCTIONS
# ==========================================

def add_order(
    telegram_id,
    fullname,
    phone,
    address,
    btc_branch,
    product_id,
    quantity,
    payment_status,
    payment_image,
    created_at
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO orders(
        telegram_id,
        fullname,
        phone,
        address,
        btc_branch,
        product_id,
        quantity,
        payment_status,
        payment_image,
        created_at
    )
    VALUES(?,?,?,?,?,?,?,?,?,?)
    """, (
        telegram_id,
        fullname,
        phone,
        address,
        btc_branch,
        product_id,
        quantity,
        payment_status,
        payment_image,
        created_at
    ))

    conn.commit()
    conn.close()


def get_orders():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM orders
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def update_payment(order_id, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE orders
    SET payment_status=?
    WHERE id=?
    """, (
        status,
        order_id
    ))

    conn.commit()
    conn.close()
