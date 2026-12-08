
"""Demonstra o ciclo de uma transação no banco de dados."""

from sistema_escolar.banco import conexao_banco


def contar_registros(conexao):
    cursos = conexao.execute(
        "SELECT COUNT(*) FROM curso"
    ).fetchone()[0]

    disciplinas = conexao.execute(
        "SELECT COUNT(*) FROM disciplina"
    ).fetchone()[0]

    return cursos, disciplinas


with conexao_banco() as conexao:
    antes = contar_registros(conexao)

print("Registros antes da operação:")
print(f"Cursos: {antes[0]}")
print(f"Disciplinas: {antes[1]}")

try:
    with conexao_banco() as conexao:
        conexao.execute(
            "INSERT INTO curso (nome) VALUES (?)",
            ("Curso de Teste do Ciclo",)
        )

        conexao.execute(
            """
            INSERT INTO disciplina (
                curso_id, nome, carga_horaria
            )
            VALUES (?, ?, ?)
            """,
            (9999, "Disciplina inválida", 40)
        )

except Exception as erro:
    print("\nErro durante a operação:")
    print(erro)

with conexao_banco() as conexao:
    depois = contar_registros(conexao)

print("\nRegistros depois da operação:")
print(f"Cursos: {depois[0]}")
print(f"Disciplinas: {depois[1]}")

if antes == depois:
    print("\nRollback confirmado! Nenhum registro foi gravado.")
else:
    print("\nAtenção: os registros foram alterados!")
