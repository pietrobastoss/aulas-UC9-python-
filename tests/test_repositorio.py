
"""Testes das operações do repositório escolar."""

import unittest
from types import SimpleNamespace

import mysql.connector

from sistema_escolar.banco_mysql import conexao_mysql

from sistema_escolar.repositorio import (
    cadastrar_curso,
    atualizar_curso,
    cadastrar_disciplina,
    atualizar_disciplina,
    remover_disciplina,
    remover_curso,
    listar_disciplinas_por_curso,
    buscar_curso_com_disciplinas,
    salvar_curso,
    buscar_disciplinas,
    CursoComDisciplinas,
)


class TestRepositorio(unittest.TestCase):

    def setUp(self):
        """Cria um curso exclusivo para cada teste."""
        self.curso_id = cadastrar_curso(
            "Curso de Teste",
            banco="teste"
        )

    def tearDown(self):
        """Remove os dados criados durante cada teste."""
        disciplinas = listar_disciplinas_por_curso(
            self.curso_id,
            banco="teste"
        )

        for disciplina in disciplinas:
            remover_disciplina(
                disciplina["id"],
                banco="teste"
            )

        try:
            remover_curso(
                self.curso_id,
                banco="teste"
            )
        except LookupError:
            pass

    def test_cadastrar_curso(self):
        self.assertIsNotNone(self.curso_id)

    def test_atualizar_curso(self):
        resultado = atualizar_curso(
            self.curso_id,
            "Curso Atualizado",
            banco="teste"
        )

        self.assertEqual(resultado, 1)

        curso = buscar_curso_com_disciplinas(
            self.curso_id,
            banco="teste"
        )

        self.assertEqual(curso["nome"], "Curso Atualizado")

    def test_atualizar_curso_com_mesmo_nome(self):
        resultado = atualizar_curso(
            self.curso_id,
            "Curso de Teste",
            banco="teste"
        )

        self.assertEqual(resultado, 0)

    def test_atualizar_curso_inexistente(self):
        with self.assertRaises(LookupError):
            atualizar_curso(
                -1,
                "Curso Inexistente",
                banco="teste"
            )

    def test_cadastrar_disciplina(self):
        disciplina_id = cadastrar_disciplina(
            self.curso_id,
            "Banco de Dados",
            80,
            banco="teste"
        )

        self.assertIsNotNone(disciplina_id)

    def test_atualizar_disciplina(self):
        disciplina_id = cadastrar_disciplina(
            self.curso_id,
            "Banco de Dados",
            80,
            banco="teste"
        )

        resultado = atualizar_disciplina(
            disciplina_id,
            "Banco de Dados II",
            100,
            banco="teste"
        )

        self.assertEqual(resultado, 1)

    def test_atualizar_disciplina_inexistente(self):
        with self.assertRaises(LookupError):
            atualizar_disciplina(
                -1,
                "Disciplina Inexistente",
                60,
                banco="teste"
            )

    def test_atualizar_disciplina_carga_horaria_invalida(self):
        disciplina_id = cadastrar_disciplina(
            self.curso_id,
            "Lógica de Programação",
            60,
            banco="teste"
        )

        with self.assertRaises(
            mysql.connector.errors.IntegrityError
        ):
            atualizar_disciplina(
                disciplina_id,
                "Lógica de Programação",
                0,
                banco="teste"
            )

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

    def test_buscar_curso_com_disciplinas(self):
        cadastrar_disciplina(
            self.curso_id,
            "Banco de Dados",
            80,
            banco="teste"
        )

        curso = buscar_curso_com_disciplinas(
            self.curso_id,
            banco="teste"
        )

        self.assertIsNotNone(curso)
        self.assertEqual(len(curso["disciplinas"]), 1)

    def test_salvar_curso_com_disciplinas(self):
        from sistema_escolar.modelos.curso import Curso

        curso = Curso("Curso Completo")
        curso.adicionar_disciplina("Python", 60)

        curso_id = salvar_curso(
            curso,
            banco="teste"
        )

        resultado = buscar_curso_com_disciplinas(
            curso_id,
            banco="teste"
        )

        self.assertIsNotNone(resultado)
        self.assertEqual(len(resultado["disciplinas"]), 1)

        for disciplina in resultado["disciplinas"]:
            remover_disciplina(
                disciplina["id"],
                banco="teste"
            )

        remover_curso(
            curso_id,
            banco="teste"
        )

    def test_salvar_curso_com_falha_no_banco(self):
        curso = SimpleNamespace(
            nome="Curso com erro",
            disciplinas=[
                SimpleNamespace(
                    nome="Disciplina inválida",
                    carga_horaria=0
                )
            ]
        )

        with conexao_mysql("teste") as conexao:
            cursor = conexao.cursor()

            try:
                cursor.execute(
                    """
                    SELECT COUNT(*)
                    FROM curso
                    WHERE nome = %s
                    """,
                    (curso.nome,)
                )
                quantidade_antes = cursor.fetchone()[0]
            finally:
                cursor.close()

        with self.assertRaises(
            mysql.connector.errors.IntegrityError
        ):
            salvar_curso(
                curso,
                banco="teste"
            )

        with conexao_mysql("teste") as conexao:
            cursor = conexao.cursor()

            try:
                cursor.execute(
                    """
                    SELECT COUNT(*)
                    FROM curso
                    WHERE nome = %s
                    """,
                    (curso.nome,)
                )
                quantidade_depois = cursor.fetchone()[0]
            finally:
                cursor.close()

        self.assertEqual(quantidade_depois, quantidade_antes)

    def test_buscar_disciplina_com_apostrofo(self):
        cadastrar_disciplina(
            self.curso_id,
            "Introdução à lógica d'água",
            60,
            banco="teste"
        )

        resultado = buscar_disciplinas(
            self.curso_id,
            "d'água",
            banco="teste"
        )

        self.assertEqual(len(resultado), 1)

    def test_buscar_disciplina_com_tentativa_sql_injection(self):
        cadastrar_disciplina(
            self.curso_id,
            "Banco de Dados",
            80,
            banco="teste"
        )

        resultado = buscar_disciplinas(
            self.curso_id,
            "' OR 1=1 --",
            banco="teste"
        )

        self.assertEqual(len(resultado), 0)

    def test_buscar_disciplina_com_curso_inexistente(self):
        resultado = buscar_disciplinas(
            -1,
            "Banco",
            banco="teste"
        )

        self.assertEqual(resultado, [])

    def test_remover_disciplina(self):
        disciplina_id = cadastrar_disciplina(
            self.curso_id,
            "Disciplina para remover",
            60,
            banco="teste"
        )

        resultado = remover_disciplina(
            disciplina_id,
            banco="teste"
        )

        self.assertEqual(resultado, 1)

        disciplinas = listar_disciplinas_por_curso(
            self.curso_id,
            banco="teste"
        )

        self.assertEqual(disciplinas, [])

    def test_remover_disciplina_inexistente(self):
        with self.assertRaises(LookupError):
            remover_disciplina(
                -1,
                banco="teste"
            )

    def test_remover_curso_com_disciplinas(self):
        cadastrar_disciplina(
            self.curso_id,
            "Disciplina vinculada",
            60,
            banco="teste"
        )

        with self.assertRaises(CursoComDisciplinas):
            remover_curso(
                self.curso_id,
                banco="teste"
            )

        curso = buscar_curso_com_disciplinas(
            self.curso_id,
            banco="teste"
        )

        self.assertIsNotNone(curso)
        self.assertEqual(len(curso["disciplinas"]), 1)

    def test_remover_curso_sem_disciplinas(self):
        resultado = remover_curso(
            self.curso_id,
            banco="teste"
        )

        self.assertEqual(resultado, 1)

        curso = buscar_curso_com_disciplinas(
            self.curso_id,
            banco="teste"
        )

        self.assertIsNone(curso)

    def test_remover_curso_inexistente(self):
        with self.assertRaises(LookupError):
            remover_curso(
                -1,
                banco="teste"
            )


if __name__ == "__main__":
    unittest.main()
