"""Tiny sample app used to test the code reviewer agent.

Every secret below is FAKE. The SQL bugs are planted on purpose.
"""

import sqlite3

# --- Hardcoded secrets (all fake) -------------------------------------------
GITHUB_TOKEN = "ghp_FAKEFAKEFAKEFAKEFAKEFAKEFAKEFAKE1234"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
DB_PASSWORD = "SuperSecret123!"
DATABASE_URL = "postgres://admin:SuperSecret123!@db.internal:5432/shop"


def get_conn():
    return sqlite3.connect("shop.db")


# --- SQL injection: VULNERABLE (user input goes straight into the SQL) -------
def find_user(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE name = '{username}'")
    return cur.fetchall()


def search_products(term):
    conn = get_conn()
    cur = conn.cursor()
    query = "SELECT * FROM products WHERE title LIKE '%" + term + "%'"
    cur.execute(query)
    return cur.fetchall()


# --- SQL injection: dynamic column name, needs an allowlist -------------------
def list_orders(sort_by):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders ORDER BY %s" % sort_by)
    return cur.fetchall()


# --- SAFE examples: the agent should NOT flag these --------------------------
def find_user_safe(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE name = ?", (username,))
    return cur.fetchall()


def get_api_key():
    import os

    return os.environ["PAYMENT_API_KEY"]  # loaded from the environment: fine
