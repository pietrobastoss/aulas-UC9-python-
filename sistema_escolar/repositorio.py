
"""Operações de acesso e manipulação dos dados do sistema escolar."""

import mysql.connector

from sistema_escolar.banco_mysql import conexao_mysql


class CursoComDisciplinas(Exception):
    """Indica que um curso não pode ser removido por possuir disciplinas."""


def cadastrar_curso(nome, banco="mysql"):
    """Cadastra um curso e retorna seu ID."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                "INSERT INTO curso (nome) VALUES (%s)",
                (nome,)
            )
            return cursor.lastrowid
        finally:
            cursor.close()


def atualizar_curso(curso_id, novo_nome, banco="mysql"):
    """Atualiza o nome de um curso pelo ID."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                UPDATE curso
                SET nome = %s
                WHERE id = %s
                """,
                (novo_nome, curso_id)
            )

            linhas_alteradas = cursor.rowcount

            if linhas_alteradas == 0:
                cursor.execute(
                    "SELECT id FROM curso WHERE id = %s",
                    (curso_id,)
                )

                if cursor.fetchone() is None:
                    raise LookupError(
                        f"Curso com ID {curso_id} não encontrado."
                    )

            return linhas_alteradas
        finally:
            cursor.close()


def cadastrar_disciplina(
    curso_id,
    nome,
    carga_horaria,
    banco="mysql"
):
    """Cadastra uma disciplina vinculada a um curso."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO disciplina
                    (curso_id, nome, carga_horaria)
                VALUES (%s, %s, %s)
                """,
                (curso_id, nome, carga_horaria)
            )
            return cursor.lastrowid
        finally:
            cursor.close()


def atualizar_disciplina(
    disciplina_id,
    novo_nome,
    nova_carga_horaria,
    banco="mysql"
):
    """Atualiza uma disciplina pelo seu ID."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                UPDATE disciplina
                SET nome = %s,
                    carga_horaria = %s
                WHERE id = %s
                """,
                (novo_nome, nova_carga_horaria, disciplina_id)
            )

            linhas_alteradas = cursor.rowcount

            if linhas_alteradas == 0:
                cursor.execute(
                    "SELECT id FROM disciplina WHERE id = %s",
                    (disciplina_id,)
                )

                if cursor.fetchone() is None:
                    raise LookupError(
                        f"Disciplina com ID {disciplina_id} "
                        "não encontrada."
                    )

            return linhas_alteradas
        finally:
            cursor.close()


def remover_disciplina(disciplina_id, banco="mysql"):
    """Remove uma disciplina pelo seu ID."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM disciplina
                WHERE id = %s
                """,
                (disciplina_id,)
            )

            linhas_removidas = cursor.rowcount

            if linhas_removidas == 0:
                raise LookupError(
                    f"Disciplina com ID {disciplina_id} "
                    "não encontrada."
                )

            return linhas_removidas
        finally:
            cursor.close()


def remover_curso(curso_id, banco="mysql"):
    """Remove um curso pelo ID, respeitando as chaves estrangeiras."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            try:
                cursor.execute(
                    """
                    DELETE FROM curso
                    WHERE id = %s
                    """,
                    (curso_id,)
                )
            except mysql.connector.Error as erro:
                if erro.errno == 1451:
                    raise CursoComDisciplinas(
                        f"O curso {curso_id} possui disciplinas "
                        "vinculadas e não pode ser removido."
                    ) from erro
                raise

            linhas_removidas = cursor.rowcount

            if linhas_removidas == 0:
                raise LookupError(
                    f"Curso com ID {curso_id} não encontrado."
                )

            return linhas_removidas
        finally:
            cursor.close()


def listar_disciplinas_por_curso(curso_id, banco="mysql"):
    """Lista as disciplinas vinculadas a um curso."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT id, curso_id, nome, carga_horaria
                FROM disciplina
                WHERE curso_id = %s
                ORDER BY id
                """,
                (curso_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()


def buscar_curso_com_disciplinas(curso_id, banco="mysql"):
    """Busca um curso e suas disciplinas."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    c.id AS curso_id,
                    c.nome AS curso_nome,
                    d.id AS disciplina_id,
                    d.nome AS disciplina_nome,
                    d.carga_horaria
                FROM curso c
                LEFT JOIN disciplina d
                    ON d.curso_id = c.id
                WHERE c.id = %s
                ORDER BY d.id
                """,
                (curso_id,)
            )

            resultados = cursor.fetchall()

            if not resultados:
                return None

            curso = {
                "id": resultados[0]["curso_id"],
                "nome": resultados[0]["curso_nome"],
                "disciplinas": []
            }

            for linha in resultados:
                if linha["disciplina_id"] is not None:
                    curso["disciplinas"].append({
                        "id": linha["disciplina_id"],
                        "nome": linha["disciplina_nome"],
                        "carga_horaria": linha["carga_horaria"]
                    })

            return curso
        finally:
            cursor.close()


def salvar_curso(curso, banco="mysql"):
    """Salva um curso e suas disciplinas em uma transação."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                "INSERT INTO curso (nome) VALUES (%s)",
                (curso.nome,)
            )

            curso_id = cursor.lastrowid

            for disciplina in curso.disciplinas:
                cursor.execute(
                    """
                    INSERT INTO disciplina
                        (curso_id, nome, carga_horaria)
                    VALUES (%s, %s, %s)
                    """,
                    (
                        curso_id,
                        disciplina.nome,
                        disciplina.carga_horaria
                    )
                )

            return curso_id
        finally:
            cursor.close()


def buscar_disciplinas(curso_id, trecho, banco="mysql"):
    """Busca disciplinas de um curso pelo nome."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT id, curso_id, nome, carga_horaria
                FROM disciplina
                WHERE curso_id = %s
                  AND nome LIKE %s
                ORDER BY id
                """,
                (curso_id, f"%{trecho}%")
            )

            return cursor.fetchall()
        finally:
            cursor.close()
