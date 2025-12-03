import sqlite3
import threading

_lock = threading.Lock()

class ConexaoDB:
    def __init__(self, path="app.db"):
        self.path = path
        # criamos conexão sob demanda para evitar problemas em threads
    def _connect(self):
        con = sqlite3.connect(self.path, check_same_thread=False)
        return con

    def consultar(self, query, params=()):
        with _lock:
            con = self._connect()
            cur = con.cursor()
            cur.execute(query, params)
            rows = cur.fetchall()
            con.close()
            return rows

    def executar(self, query, params=()):
        with _lock:
            con = self._connect()
            cur = con.cursor()
            cur.execute(query, params)
            con.commit()
            con.close()
