
import sqlite3

conexao = sqlite3.connect("dados/aula06.db")

resultado = conexao.execute(
    "SELECT * FROM curso WHERE nome = ?",
    ("Curso que sera desfeito",)
).fetchall()

print("Registros encontrados:", resultado)

conexao.close()
