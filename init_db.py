import sqlite3
conn = sqlite3.connect("app.db")
cur = conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT
)""")
# Inserir exemplo se tabela estiver vazia
cur.execute("SELECT COUNT(*) FROM usuarios")
if cur.fetchone()[0] == 0:
    cur.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", ("Manrique Exemplo", "manrique@example.com"))
conn.commit()
conn.close()
print("Banco inicial (app.db) criado/atualizado.")
