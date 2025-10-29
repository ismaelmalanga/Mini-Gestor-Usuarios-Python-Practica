import sqlite3

def conectar():
    conn = sqlite3.connect("usuarios.db")
    #Crea un tabla nueva si no existe usuarios.db dentro del proyecto.
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()
    return conn
