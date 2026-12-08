
import sqlite3

conexao = sqlite3.connect("dados/aula06.db")

resultado = conexao.execute(
    "SELECT id, nome FROM curso WHERE nome = ?",
    ("Curso de Teste A07",)
).fetchall()

print("Registro encontrado:", resultado)

conexao.close()
