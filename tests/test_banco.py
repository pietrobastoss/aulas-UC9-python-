
"""Testes do módulo de conexão com o banco de dados."""

import sqlite3
import tempfile
import unittest
from pathlib import Path

from sistema_escolar.banco import abrir, caminho_banco, conexao_banco


RAIZ = Path(__file__).resolve().parent.parent


class TestBanco(unittest.TestCase):

    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)

        self.caminho = Path(pasta.name) / "aula06.db"

        conexao = sqlite3.connect(self.caminho)

        for script in ("esquema.sql", "dados.sql"):
            caminho_script = RAIZ / "sql" / script
            conexao.executescript(
                caminho_script.read_text(encoding="utf-8")
            )

        conexao.close()

    def contar_cursos(self):
        conexao = sqlite3.connect(self.caminho)

        try:
            return conexao.execute(
                "SELECT COUNT(*) FROM curso"
            ).fetchone()[0]
        finally:
            conexao.close()

    def test_caminho_padrao(self):
        esperado = RAIZ / "dados" / "aula06.db"
        self.assertEqual(caminho_banco(), esperado)

    def test_abrir_liga_chaves_estrangeiras(self):
        conexao = abrir(self.caminho)
        self.addCleanup(conexao.close)

        resultado = conexao.execute(
            "PRAGMA foreign_keys"
        ).fetchone()

        self.assertEqual(resultado, (1,))

    def test_bloco_grava_quando_termina_bem(self):
        antes = self.contar_cursos()

        with conexao_banco(self.caminho) as conexao:
            conexao.execute(
                "INSERT INTO curso (nome) VALUES (?)",
                ("Curso de Teste",)
            )

        self.assertEqual(self.contar_cursos(), antes + 1)

    def test_abrir_recusa_banco_inexistente(self):
        inexistente = self.caminho.parent / "nao_existe.db"

        with self.assertRaises(FileNotFoundError):
            abrir(inexistente)

        self.assertFalse(inexistente.exists())

    def test_erro_desfaz_operacoes_anteriores(self):
        with self.assertRaises(sqlite3.IntegrityError):
            with conexao_banco(self.caminho) as conexao:
                conexao.execute(
                    "INSERT INTO curso (nome) VALUES (?)",
                    ("Curso que sera desfeito",)
                )

                conexao.execute(
                    """
                    INSERT INTO disciplina (nome, carga_horaria)
                    VALUES (?, ?)
                    """,
                    ("Disciplina inválida", 40)
                )

        verificacao = sqlite3.connect(self.caminho)

        try:
            resultado = verificacao.execute(
                "SELECT COUNT(*) FROM curso WHERE nome = ?",
                ("Curso que sera desfeito",)
            ).fetchone()[0]
        finally:
            verificacao.close()

        self.assertEqual(resultado, 0)

    def test_conexao_fica_fechada_depois_de_erro(self):
        conexao = None

        with self.assertRaises(sqlite3.IntegrityError):
            with conexao_banco(self.caminho) as conexao:
                conexao.execute(
                    """
                    INSERT INTO disciplina (nome, carga_horaria)
                    VALUES (?, ?)
                    """,
                    ("Disciplina inválida", 40)
                )

        with self.assertRaises(sqlite3.ProgrammingError):
            conexao.execute("SELECT 1")


if __name__ == "__main__":
    unittest.main()
