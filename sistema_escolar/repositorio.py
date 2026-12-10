
"""Operações de persistência no banco de dados MariaDB/MySQL."""

from sistema_escolar.banco_mysql import conexao_mysql
from sistema_escolar.modelos.curso import Curso
from sistema_escolar.modelos.disciplina import Disciplina



def cadastrar_curso(nome, banco="mysql"):
    """Cadastra um curso e retorna o ID gerado."""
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


def cadastrar_disciplina(curso_id, nome, carga_horaria, banco="mysql"):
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


def listar_disciplinas_por_curso(curso_id, banco="mysql"):
    """Lista as disciplinas cadastradas em determinado curso."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                SELECT id, nome, carga_horaria
                FROM disciplina
                WHERE curso_id = %s
                """,
                (curso_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
def buscar_curso_com_disciplinas(curso_id, banco="mysql"):
    """Busca um curso e transforma os registros em objetos Python."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                "SELECT id, nome FROM curso WHERE id = %s",
                (curso_id,)
            )

            registro_curso = cursor.fetchone()

            if registro_curso is None:
                return None

            curso = Curso(registro_curso[1])

            cursor.execute(
                """
                SELECT nome, carga_horaria
                FROM disciplina
                WHERE curso_id = %s
                """,
                (curso_id,)
            )

            registros_disciplinas = cursor.fetchall()

            for registro in registros_disciplinas:
                curso.adicionar_disciplina(
                    registro[0],
                    registro[1]
                )

            return curso

        finally:
            cursor.close()


def salvar_curso(curso, banco="mysql"):
    """Salva um curso e suas disciplinas em uma única transação."""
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
    """Busca disciplinas de um curso usando parâmetros SQL."""
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                SELECT id, nome, carga_horaria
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
