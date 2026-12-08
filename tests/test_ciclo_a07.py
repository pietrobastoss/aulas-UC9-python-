
from sistema_escolar.banco import conexao_banco

with conexao_banco() as conexao:
    conexao.execute(
        "INSERT INTO curso (nome) VALUES (?)",
        ("Curso de Teste A07",)
    )

print("Commit realizado com sucesso!")
