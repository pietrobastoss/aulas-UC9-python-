
"""Cadastra um lote de disciplinas com segurança."""

import sqlite3

from sistema_escolar.banco import conexao_banco


LOTE = [
    (
        "INSERT INTO disciplina (curso_id, nome, carga_horaria) "
        "VALUES (1, 'Disciplina de Teste', 40)"
    ),
    (
        "INSERT INTO disciplina (curso_id, nome, carga_horaria) "
        "VALUES (9999, 'Disciplina inválida', 60)"
    ),
]


def contar_disciplinas():
    """Consulta a quantidade de disciplinas em uma nova conexão."""
    with conexao_banco() as conexao:
        return conexao.execute(
            "SELECT COUNT(*) FROM disciplina"
        ).fetchone()[0]


def main():
    antes = contar_disciplinas()
    print(f"Disciplinas antes: {antes}")

    try:
        with conexao_banco() as conexao:
            for comando in LOTE:
                conexao.execute(comando)

    except sqlite3.IntegrityError as erro:
        print(f"Lote recusado: {erro}")

    depois = contar_disciplinas()
    print(f"Disciplinas depois: {depois}")

    if antes == depois:
        print("Rollback confirmado! Nenhuma disciplina foi gravada.")
    else:
        print("Atenção: a quantidade de disciplinas foi alterada!")


if __name__ == "__main__":
    main()
