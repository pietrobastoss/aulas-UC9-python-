"""A03: testes por partição e valor-limite, e o teste de regressão do defeito."""
import unittest

from pedidos import processar_pedidos
from retirada import pode_retirar, saldo_apos_retirada


class PodeRetirar(unittest.TestCase):
    def test_pedido_dentro_da_faixa_e_aceito(self):
        self.assertIs(pode_retirar(3, 2), True)
        self.assertEqual(saldo_apos_retirada(3, 2), 1)

    def test_particao_zero_ou_negativo_recusada(self):
        self.assertIs(pode_retirar(3, -1), False)
        self.assertEqual(saldo_apos_retirada(3, -1), 3)

    def test_particao_acima_do_disponivel_recusada(self):
        self.assertIs(pode_retirar(3, 5), False)
        self.assertEqual(saldo_apos_retirada(3, 5), 3)

    def test_valores_limite_0_1_disponivel_e_disponivel_mais_1(self):
        # Limite 0 (borda da recusa por não positivo)
        self.assertIs(pode_retirar(3, 0), False)
        self.assertEqual(saldo_apos_retirada(3, 0), 3)

        # Limite 1 (mínimo aceito quando há estoque)
        self.assertIs(pode_retirar(3, 1), True)
        self.assertEqual(saldo_apos_retirada(3, 1), 2)

        # Limite igual ao disponível (aceito; saldo zera)
        self.assertIs(pode_retirar(3, 3), True)
        self.assertEqual(saldo_apos_retirada(3, 3), 0)

        # Limite disponível + 1 (primeira recusa por excesso)
        self.assertIs(pode_retirar(3, 4), False)
        self.assertEqual(saldo_apos_retirada(3, 4), 3)

    def test_estoque_zerado(self):
        self.assertIs(pode_retirar(0, 1), False)
        self.assertEqual(saldo_apos_retirada(0, 1), 0)
        self.assertIs(pode_retirar(0, 0), False)
        self.assertEqual(saldo_apos_retirada(0, 0), 0)


class Regressao(unittest.TestCase):
    def test_sequencia_2_5_menos_1_com_3_disponiveis(self):
        saldo, aceitos = processar_pedidos(3, [2, 5, -1])
        self.assertEqual(aceitos, [2])
        self.assertEqual(saldo, 1)


if __name__ == "__main__":
    unittest.main()