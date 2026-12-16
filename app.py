import sqlite3


def login(username: str, password: str) -> bool:
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Consulta segura: uso de placeholders parametrizados (?)
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()

    conn.close()
    return user is not None


if __name__ == "__main__":
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")
    if login(user_input, pass_input):
        print("Login realizado com sucesso!")
    else:
        print("Credenciais inválidas.")
