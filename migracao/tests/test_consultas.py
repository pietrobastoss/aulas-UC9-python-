import unittest

from sistema_escolar.servicos.consultas import listar_alunos_ativos


class TestListarAlunosAtivos(unittest.TestCase):
    def setUp(self):
        self.alunos = [
            {"nome": "João", "ativo": True},
            {"nome": "Ana", "ativo": False},
            {"nome": "Carlos", "ativo": True},
        ]

    def test_retorna_apenas_alunos_ativos_na_ordem(self):
        self.assertEqual(
            listar_alunos_ativos(self.alunos),
            ["João", "Carlos"],
        )

    def test_lista_vazia_retorna_lista_vazia(self):
        self.assertEqual(listar_alunos_ativos([]), [])

    def test_nao_altera_lista_recebida(self):
        original = [aluno.copy() for aluno in self.alunos]
        listar_alunos_ativos(self.alunos)
        self.assertEqual(self.alunos, original)


if __name__ == "__main__":
    unittest.main()
