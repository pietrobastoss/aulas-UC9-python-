
"""Testes das operações do repositório MariaDB."""

import unittest

from sistema_escolar.banco_mysql import conexao_mysql
from sistema_escolar.modelos.curso import Curso
from sistema_escolar.modelos.disciplina import Disciplina
from sistema_escolar.repositorio import (
    cadastrar_curso,
    cadastrar_disciplina,
    listar_disciplinas_por_curso,
    buscar_curso_com_disciplinas,
    salvar_curso,
    buscar_disciplinas,
)


class TestRepositorio(unittest.TestCase):

    def setUp(self):
        """Prepara um curso exclusivo para cada teste."""
        self.curso_id = cadastrar_curso(
            "Curso temporário de teste",
            banco="teste"
        )

    def tearDown(self):
        """Remove os registros criados durante o teste."""
        with conexao_mysql("teste") as conexao:
            cursor = conexao.cursor()

            try:
                cursor.execute(
                    "DELETE FROM disciplina WHERE curso_id = %s",
                    (self.curso_id,)
                )

                cursor.execute(
                    "DELETE FROM curso WHERE id = %s",
                    (self.curso_id,)
                )
            finally:
                cursor.close()

    def test_cadastrar_curso(self):
        self.assertIsInstance(self.curso_id, int)
        self.assertGreater(self.curso_id, 0)

    def test_cadastrar_disciplina(self):
        disciplina_id = cadastrar_disciplina(
            self.curso_id,
            "Disciplina Teste",
            60,
            banco="teste"
        )

        self.assertIsInstance(disciplina_id, int)
        self.assertGreater(disciplina_id, 0)

    def test_listar_disciplinas_por_curso(self):
        cadastrar_disciplina(
            self.curso_id,
            "Banco de Dados",
            80,
            banco="teste"
        )

        disciplinas = listar_disciplinas_por_curso(
            self.curso_id,
            banco="teste"
        )

        self.assertEqual(len(disciplinas), 1)
        self.assertEqual(disciplinas[0][1], "Banco de Dados")
        self.assertEqual(disciplinas[0][2], 80)

    def test_buscar_curso_com_disciplinas(self):
        cadastrar_disciplina(
            self.curso_id,
            "Python",
            60,
            banco="teste"
        )

        curso = buscar_curso_com_disciplinas(
            self.curso_id,
            banco="teste"
        )

        self.assertIsInstance(curso, Curso)
        self.assertEqual(curso.nome, "Curso temporário de teste")
        self.assertEqual(len(curso.disciplinas), 1)
        self.assertIsInstance(curso.disciplinas[0], Disciplina)
        self.assertEqual(curso.disciplinas[0].nome, "Python")

    def test_salvar_curso_com_disciplinas(self):
        curso = Curso("Desenvolvimento Web")
        curso.adicionar_disciplina("HTML e CSS", 60)
        curso.adicionar_disciplina("Python", 80)

        curso_id = salvar_curso(curso, banco="teste")

        curso_salvo = buscar_curso_com_disciplinas(
            curso_id,
            banco="teste"
        )

        self.assertIsInstance(curso_salvo, Curso)
        self.assertEqual(curso_salvo.nome, "Desenvolvimento Web")
        self.assertEqual(len(curso_salvo.disciplinas), 2)

        self.assertEqual(
            curso_salvo.disciplinas[0].nome,
            "HTML e CSS"
        )

        self.assertEqual(
            curso_salvo.disciplinas[1].nome,
            "Python"
        )

        # Remove o curso criado neste teste.
        with conexao_mysql("teste") as conexao:
            cursor = conexao.cursor()

            try:
                cursor.execute(
                    "DELETE FROM disciplina WHERE curso_id = %s",
                    (curso_id,)
                )

                cursor.execute(
                    "DELETE FROM curso WHERE id = %s",
                    (curso_id,)
                )
            finally:
                cursor.close()

    def test_salvar_curso_com_falha_no_banco(self):
        curso = Curso("Curso para Testar Rollback")

        curso.adicionar_disciplina("Python", 60)

        disciplina_invalida = curso.adicionar_disciplina(
            "Banco de Dados",
            80
        )

        # Provoca uma falha na restrição CHECK do MariaDB.
        disciplina_invalida.carga_horaria = 0

        with self.assertRaises(Exception):
            salvar_curso(curso, banco="teste")

        with conexao_mysql("teste") as conexao:
            cursor = conexao.cursor()

            try:
                cursor.execute(
                    """
                    SELECT COUNT(*)
                    FROM curso
                    WHERE nome = %s
                    """,
                    ("Curso para Testar Rollback",)
                )

                quantidade = cursor.fetchone()[0]
                self.assertEqual(quantidade, 0)

            finally:
                cursor.close()

    def test_buscar_disciplina_com_apostrofo(self):
        cadastrar_disciplina(
            self.curso_id,
            "D'Avila",
            60,
            banco="teste"
        )

        resultado = buscar_disciplinas(
            self.curso_id,
            "D'Avila",
            banco="teste"
        )

        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0][1], "D'Avila")

    def test_buscar_disciplina_com_tentativa_sql_injection(self):
        cadastrar_disciplina(
            self.curso_id,
            "Python",
            60,
            banco="teste"
        )

        resultado = buscar_disciplinas(
            self.curso_id,
            "' OR 1=1 -- ",
            banco="teste"
        )

        self.assertEqual(len(resultado), 0)

    def test_buscar_disciplina_com_curso_inexistente(self):
        resultado = buscar_disciplinas(
            999999,
            "Python",
            banco="teste"
        )

        self.assertEqual(len(resultado), 0)


if __name__ == "__main__":
    unittest.main()
