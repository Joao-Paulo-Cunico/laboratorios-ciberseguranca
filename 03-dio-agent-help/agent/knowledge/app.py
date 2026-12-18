import sqlite3

def fazer_login(usuario: str, senha: str) -> str:
    query = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"

    with sqlite3.connect("banco_de_dados.db") as conexao:
        cursor = conexao.cursor()
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido"
    else:
        return "Acesso Negado"