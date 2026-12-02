"""Testes de kits.regras e do app. Rode da raiz: python -m unittest -v"""
import unittest

from app import descrever
from kits.regras import QuantidadeInvalida, ler_quantidade


class LerQuantidade(unittest.TestCase):
    def test_inteiro_positivo_e_aceito(self):
        self.assertEqual(ler_quantidade("2"), 2)

    def test_espacos_e_sinal_positivo_sao_aceitos(self):
        self.assertEqual(ler_quantidade(" +3 "), 3)

    def test_zero_e_negativos_levantam_quantidade_invalida(self):
        for entrada in ("0", "-1"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(QuantidadeInvalida):
                    ler_quantidade(entrada)

    def test_texto_nao_inteiro_levanta_com_causa_value_error(self):
        for entrada in ("abc", "3.5"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(QuantidadeInvalida) as ctx:
                    ler_quantidade(entrada)
                self.assertIsInstance(ctx.exception.__cause__, ValueError)

    def test_quantidade_invalida_herda_de_value_error(self):
        self.assertTrue(issubclass(QuantidadeInvalida, ValueError))

    def test_none_levanta_type_error(self):
        with self.assertRaises(TypeError):
            ler_quantidade(None)


class App(unittest.TestCase):
    def test_descrever_valido(self):
        self.assertEqual(descrever("2"), "Quantidade pronta: 2")

    def test_descrever_invalido_mostra_motivo(self):
        self.assertTrue(descrever("abc").startswith("Entrada recusada: 'abc'"))


if __name__ == "__main__":
    unittest.main()