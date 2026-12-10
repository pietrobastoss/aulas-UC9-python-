import unittest

from sistema_escolar.servicos.matriculas import (
    pode_matricular,
    processar_solicitacoes,
    vagas_apos_matricula,
)


class TestRegrasMatricula(unittest.TestCase):
    def test_solicitacao_dentro_da_disponibilidade_e_aceita(self):
        self.assertTrue(pode_matricular(3, 2))
        self.assertEqual(vagas_apos_matricula(3, 2), 1)

    def test_solicitacao_zero_ou_negativa_e_recusada(self):
        self.assertFalse(pode_matricular(3, 0))
        self.assertFalse(pode_matricular(3, -1))
        self.assertEqual(vagas_apos_matricula(3, -1), 3)

    def test_solicitacao_acima_das_vagas_e_recusada(self):
        self.assertFalse(pode_matricular(3, 4))
        self.assertEqual(vagas_apos_matricula(3, 4), 3)

    def test_valores_limite(self):
        self.assertFalse(pode_matricular(3, 0))
        self.assertTrue(pode_matricular(3, 1))
        self.assertTrue(pode_matricular(3, 3))
        self.assertFalse(pode_matricular(3, 4))

    def test_turma_sem_vagas_nao_aceita_matricula(self):
        self.assertFalse(pode_matricular(0, 1))
        self.assertEqual(vagas_apos_matricula(0, 1), 0)

    def test_regressao_nao_deixa_vagas_negativas(self):
        saldo, aceitas = processar_solicitacoes(3, [2, 5, -1])
        self.assertEqual(aceitas, [2])
        self.assertEqual(saldo, 1)


if __name__ == "__main__":
    unittest.main()
