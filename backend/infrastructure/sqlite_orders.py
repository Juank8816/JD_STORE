import sqlite3
from contextlib import closing
class SQLiteOrders:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS pedidos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, celular TEXT NOT NULL, gorra TEXT NOT NULL, cantidad INTEGER NOT NULL, fecha TEXT DEFAULT CURRENT_TIMESTAMP)')
    def save(self, order):
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute('INSERT INTO pedidos(nombre,celular,gorra,cantidad) VALUES (?,?,?,?)',(order.name,order.phone,order.reference + (' | '+order.variant if order.variant else ''),order.quantity)).lastrowid
