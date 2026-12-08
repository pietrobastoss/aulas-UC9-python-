
from sistema_escolar.banco import conexao_banco

try:
    with conexao_banco() as conexao:
        conexao.execute(
            "INSERT INTO curso (nome) VALUES (?)",
            ("Curso que sera desfeito",)
        )

        # Provoca uma falha: curso_id é obrigatório.
        conexao.execute(
            "INSERT INTO disciplina (nome, carga_horaria) VALUES (?, ?)",
            ("Disciplina inválida", 40)
        )

except Exception as erro:
    print("Erro capturado:", erro)

print("Teste de rollback finalizado.")
