import sqlite3
from datetime import datetime

class Database:
    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys=ON")
        self._create()

    def _create(self):
        self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            role TEXT NOT NULL CHECK(role IN ('owner','admin','seller','viewer')),
            active INTEGER NOT NULL DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS sales(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            total INTEGER NOT NULL CHECK(total > 0),
            cash INTEGER NOT NULL DEFAULT 0,
            card INTEGER NOT NULL DEFAULT 0,
            plastic INTEGER NOT NULL DEFAULT 0,
            note TEXT,
            seller_id INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY(seller_id) REFERENCES users(id)
        );
        CREATE TABLE IF NOT EXISTS audit_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            actor_id INTEGER,
            action TEXT NOT NULL,
            entity TEXT NOT NULL,
            entity_id INTEGER,
            details TEXT,
            created_at TEXT NOT NULL
        );
        """)
        if not self.conn.execute("SELECT id FROM users WHERE role='owner'").fetchone():
            self.conn.execute("INSERT INTO users(username,role) VALUES(?,?)", ("SAMAN","owner"))
        self.conn.commit()

    def add_sale(self, product, total, cash, card, plastic, note, seller_id):
        if cash + card + plastic != total:
            raise ValueError("Payment sum mismatch")
        cur = self.conn.execute(
            """INSERT INTO sales(product,total,cash,card,plastic,note,seller_id,created_at)
               VALUES(?,?,?,?,?,?,?,?)""",
            (product, total, cash, card, plastic, note, seller_id, datetime.now().astimezone().isoformat(timespec="seconds"))
        )
        self.conn.execute(
            "INSERT INTO audit_log(actor_id,action,entity,entity_id,details,created_at) VALUES(?,?,?,?,?,?)",
            (seller_id, "CREATE", "sale", cur.lastrowid, product, datetime.now().astimezone().isoformat(timespec="seconds"))
        )
        self.conn.commit()

    def get_sales(self, role, user_id):
        if role in ("owner", "admin"):
            rows = self.conn.execute("""SELECT s.*,u.username seller FROM sales s
                JOIN users u ON u.id=s.seller_id ORDER BY s.id DESC""").fetchall()
        elif role == "seller":
            rows = self.conn.execute("""SELECT s.*,u.username seller FROM sales s
                JOIN users u ON u.id=s.seller_id WHERE s.seller_id=? ORDER BY s.id DESC""", (user_id,)).fetchall()
        else:
            return []
        return [dict(r) for r in rows]

    def get_users(self):
        return [dict(r) for r in self.conn.execute("SELECT id,username,role FROM users WHERE active=1 ORDER BY id")]
