import unittest

from sistema_escolar.modelos import Aluno, Curso, Disciplina, Professor
from sistema_escolar.servicos.validacoes import QuantidadeInvalida


class TestAlunoProfessor(unittest.TestCase):
    def test_cria_aluno(self):
        aluno = Aluno("A001", "João da Silva")
        self.assertEqual(aluno.codigo, "A001")
        self.assertEqual(aluno.nome, "João da Silva")

    def test_cria_professor(self):
        professor = Professor("P001", "Marina Souza", "Programação")
        self.assertEqual(professor.area, "Programação")

    def test_recusa_campos_vazios(self):
        with self.assertRaises(ValueError):
            Aluno("", "João")
        with self.assertRaises(ValueError):
            Professor("P001", " ", "Programação")


class TestCursoDisciplina(unittest.TestCase):
    def test_cria_disciplina_e_valida_carga_horaria(self):
        disciplina = Disciplina("Banco de Dados", 80)
        self.assertEqual(disciplina.carga_horaria, 80)
        with self.assertRaises(QuantidadeInvalida):
            Disciplina("Banco de Dados", 0)

    def test_curso_adiciona_disciplina_e_soma_carga_horaria(self):
        curso = Curso("Desenvolvimento de Sistemas")
        primeira = curso.adicionar_disciplina("Lógica", 60)
        curso.adicionar_disciplina("Banco de Dados", 80)
        self.assertIn(primeira, curso.disciplinas)
        self.assertEqual(curso.total_carga_horaria(), 140)

    def test_cursos_nao_compartilham_lista_de_disciplinas(self):
        curso_a = Curso("Desenvolvimento de Sistemas")
        curso_b = Curso("Administração")
        curso_a.adicionar_disciplina("Lógica", 60)
        self.assertEqual(len(curso_a.disciplinas), 1)
        self.assertEqual(len(curso_b.disciplinas), 0)

    def test_lista_de_disciplinas_nao_pode_ser_alterada_externamente(self):
        curso = Curso("Desenvolvimento de Sistemas")
        with self.assertRaises(AttributeError):
            curso.disciplinas.append(Disciplina("Lógica", 60))

    def test_recusa_nome_de_curso_vazio(self):
        with self.assertRaises(ValueError):
            Curso("   ")


if __name__ == "__main__":
    unittest.main()
