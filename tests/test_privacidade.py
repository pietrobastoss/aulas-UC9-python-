import unittest

from sistema_escolar.servicos.privacidade import (
    CAMPOS_NECESSARIOS,
    campos_sem_finalidade,
    parece_dado_pessoal,
)


class TestPrivacidade(unittest.TestCase):
    def test_identifica_colunas_extras_na_ordem(self):
        cabecalho = ["codigo", "email", "nome", "telefone", "curso"]
        self.assertEqual(
            campos_sem_finalidade(cabecalho, CAMPOS_NECESSARIOS),
            ["email", "telefone"],
        )

    def test_ignora_espacos_e_maiusculas(self):
        self.assertEqual(
            campos_sem_finalidade([" Codigo ", "NOME", "Curso"]),
            [],
        )

    def test_detecta_email_e_cpf(self):
        self.assertTrue(parece_dado_pessoal("contato@exemplo.test"))
        self.assertTrue(parece_dado_pessoal("CPF 123.456.789-00"))

    def test_nao_marca_texto_comum(self):
        for valor in ("A001", "João da Silva", "Desenvolvimento de Sistemas", ""):
            with self.subTest(valor=valor):
                self.assertFalse(parece_dado_pessoal(valor))

    def test_none_nao_e_dado_pessoal(self):
        self.assertFalse(parece_dado_pessoal(None))


if __name__ == "__main__":
    unittest.main()
