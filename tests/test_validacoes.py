import unittest

from sistema_escolar.servicos.validacoes import (
    QuantidadeInvalida,
    ler_inteiro_positivo,
    validar_inteiro_positivo,
)


class TestValidacoes(unittest.TestCase):
    def test_le_inteiro_positivo(self):
        self.assertEqual(ler_inteiro_positivo("2"), 2)
        self.assertEqual(ler_inteiro_positivo(" +3 "), 3)

    def test_recusa_zero_e_negativos(self):
        for valor in ("0", "-1"):
            with self.subTest(valor=valor):
                with self.assertRaises(QuantidadeInvalida):
                    ler_inteiro_positivo(valor)

    def test_recusa_texto_nao_inteiro(self):
        for valor in ("abc", "3.5", None):
            with self.subTest(valor=valor):
                with self.assertRaises(QuantidadeInvalida):
                    ler_inteiro_positivo(valor)

    def test_recusa_bool_float_e_string_no_validador(self):
        for valor in (True, False, 1.5, "2", 0, -1):
            with self.subTest(valor=valor):
                with self.assertRaises(QuantidadeInvalida):
                    validar_inteiro_positivo(valor)

    def test_causa_original_e_preservada(self):
        with self.assertRaises(QuantidadeInvalida) as contexto:
            ler_inteiro_positivo("abc")
        self.assertIsInstance(contexto.exception.__cause__, ValueError)


if __name__ == "__main__":
    unittest.main()
