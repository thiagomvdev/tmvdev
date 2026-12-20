"""
App de laboratório: sistema de login simples com SQLite.

USO EXCLUSIVO EM AMBIENTE DE LABORATÓRIO, com dados fictícios.
Não publique nem use este código em produção.

Executar:  python app.py
"""

import sqlite3

DB_PATH = "lab.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS users")
    cur.execute(
        "CREATE TABLE users ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "username TEXT NOT NULL, "
        "password TEXT NOT NULL, "
        "role TEXT NOT NULL)"
    )
    cur.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        [
            ("admin", "admin123", "administrador"),
            ("maria", "senha-da-maria", "usuario"),
            ("joao", "senha-do-joao", "usuario"),
        ],
    )
    conn.commit()
    conn.close()


def login(username, password):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    query = (
        "SELECT id, username, role FROM users "
        "WHERE username = '" + username + "' "
        "AND password = '" + password + "'"
    )
    cur.execute(query)
    user = cur.fetchone()

    conn.close()
    return user


def main():
    init_db()
    print("=== Login do sistema de laboratório ===")
    username = input("Usuário: ")
    password = input("Senha: ")

    user = login(username, password)
    if user:
        print(f"Login realizado. Bem-vindo, {user[1]} (perfil: {user[2]}).")
    else:
        print("Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
