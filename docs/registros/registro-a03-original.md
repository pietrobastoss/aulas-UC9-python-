# Registro A03 — Prever, rastrear, depurar: a regra antes do código

Aluno: Pietro
Turma: TDS
Data da aula: 2026-12-01
Exportado em: 01/12/2026, 20:12:45

## Respostas (15 de 15 registradas)

1. Para pode_retirar com disponível 3, qual conjunto cobre os valores-limite entre as partições?
   Resposta do aluno: 0, 1, 3 e 4
2. O cliente relata saldo negativo. Qual é o primeiro passo?
   Resposta do aluno: Reproduzir com a entrada relatada e registrar o resultado observado
3. O pseudocódigo diz: SE solicitada maior que 0 E solicitada menor ou igual a disponível. Qual tradução preserva a regra?
   Resposta do aluno: solicitada > 0 and solicitada <= disponivel
4. A dupla troca operadores um a um até a saída coincidir com o esperado, sem registrar hipótese.
   Resposta do aluno: É problema
5. Na tabela de casos independentes, a linha C02 começa com o saldo final de C01 em vez do disponível informado.
   Resposta do aluno: É problema
6. Depois de achar o defeito, a dupla faz o commit com a chamada breakpoint() ainda no laço.
   Resposta do aluno: É problema
7. Antes de corrigir, a dupla escreve um teste que reproduz o defeito e confirma que ele falha.
   Resposta do aluno: Não é problema
8. Os testes cobrem os limites 0, 1, disponível e disponível + 1, além de um representante de cada partição.
   Resposta do aluno: Não é problema
9. saldo_apos_retirada devolve 0 depois de uma retirada que usa todo o estoque, e a dupla registra isso como resultado válido.
   Resposta do aluno: Não é problema
10. Falta o valor-limite de pedir exatamente o disponível (3 com 3 disponíveis).
   Resposta do aluno: É problema real
11. Falta a partição de pedido zero ou negativo.
   Resposta do aluno: Não é problema
12. Os testes deveriam mostrar o resultado com print em vez de usar assert.
   Resposta do aluno: Não é problema
13. O relatório não registra a entrada que reproduz o defeito nem o resultado observado.
   Resposta do aluno: É problema real
14. Não cita teste de regressão; "funcionou" não diz qual caso foi verificado.
   Resposta do aluno: É problema real
15. O relatório deveria trazer o nome de quem escreveu o código com defeito.
   Resposta do aluno: Não é problema

## Situações marcadas para discussão

Nenhuma situação marcada.

## Registros da prática

Fiz o pseudocódigo e o rastreio antes de rodar o código, completei retirada.py, escrevi os testes de partição, limites e regressão (que falhou no [2, 5] vs [2]), achei o bug do `or` em pedidos.py com o depurador, corrigi usando retirada.py e anotei tudo em defeito.md.

## Minha reflexão

Prever antes de executar e olhar os valores no depurador evita chutar correções, e o teste de regressão garante que o erro não volte.

## Rascunhos editados no Atelier

### rastreio.md

# Rastreio da retirada

## Pseudocódigo
FUNÇÃO pode_retirar(disponivel, solicitada)
  SE solicitada > 0 E solicitada <= disponivel ENTÃO
    DEVOLVER Verdadeiro
  SENÃO
    DEVOLVER Falso
  FIM SE
FIM

FUNÇÃO saldo_apos_retirada(disponivel, solicitada)
  SE pode_retirar(disponivel, solicitada) ENTÃO
    DEVOLVER disponivel - solicitada
  SENÃO
    DEVOLVER disponivel
  FIM SE
FIM

## Casos independentes
| Caso | Disponível | Solicitada | Condição | Permitida | Saldo |
|---|---|---|---|---|---|
| C01 | 3 | 2 | 2 > 0 E 2 <= 3 (Verdadeiro) | True | 1 |
| C02 | 3 | 4 | 4 > 0 E 4 <= 3 (Falso) | False | 3 |
| C03 | 3 | 3 | 3 > 0 E 3 <= 3 (Verdadeiro) | True | 0 |
| C04 | 3 | 0 | 0 > 0 E 0 <= 3 (Falso) | False | 3 |
| C05 | 0 | 1 | 1 > 0 E 1 <= 0 (Falso) | False | 0 |
| C06 | 3 | -1 | -1 > 0 E -1 <= 3 (Falso) | False | 3 |

## Pedidos encadeados (início: 3)
| Pedido | Disponível antes | Aceito? | Disponível depois |
|---|---|---|---|
| 2 | 3 | Sim | 1 |
| 5 | 1 | Não | 1 |
| -1 | 1 | Não | 1 |


### retirada.py

"""A03: complete as duas funções depois de escrever o pseudocódigo.

Contrato: disponivel é inteiro não negativo; solicitada é inteiro.
None é uma lacuna intencional e faz o programa mostrar PENDENTE.
"""


def pode_retirar(disponivel, solicitada):
    return solicitada > 0 and solicitada <= disponivel


def saldo_apos_retirada(disponivel, solicitada):
    if pode_retirar(disponivel, solicitada):
        return disponivel - solicitada
    return disponivel


if __name__ == "__main__":
    casos = [(3, 2), (3, 4), (3, 3), (3, 0), (0, 1), (3, -1)]
    for disponivel, solicitada in casos:
        permitida = pode_retirar(disponivel, solicitada)
        saldo = saldo_apos_retirada(disponivel, solicitada)
        print(
            "Disponivel:", disponivel,
            "| Solicitada:", solicitada,
            "| Permitida:", "PENDENTE" if permitida is None else permitida,
            "| Saldo:", "PENDENTE" if saldo is None else saldo,
        )

### test_retirada.py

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

### pedidos.py

"""A03: processa pedidos em sequência. O cliente relatou saldo negativo."""
from retirada import pode_retirar, saldo_apos_retirada


def processar_pedidos(disponivel, pedidos):
    aceitos = []
    for pedido in pedidos:
        if pode_retirar(disponivel, pedido):
            disponivel = saldo_apos_retirada(disponivel, pedido)
            aceitos.append(pedido)
    return disponivel, aceitos


if __name__ == "__main__":
    saldo, aceitos = processar_pedidos(3, [2, 5, -1])
    print("Aceitos:", aceitos)
    print("Saldo final:", saldo)

### defeito.md


# Relatório de defeito

Entrada que reproduz: processar_pedidos(3, [2, 5, -1])
Resultado esperado: saldo final 1 e aceitos [2]
Resultado observado: saldo final -4 e aceitos [2, 5] (no unittest, test_sequencia_2_5_menos_1_com_3_disponiveis falhou com AssertionError: Lists differ: [2, 5] != [2])
Hipótese: a condição do if em processar_pedidos usa `or` em vez de `and`, aceitando pedidos positivos mesmo quando são maiores que o disponível e reduzindo o saldo abaixo de zero.
Observação no depurador (pedido, disponivel, condição em cada volta):
- Volta 1: pedido = 2, disponivel = 3 (antes); condição (2 > 0 or 2 <= 3) avaliou True -> disponivel passou a 1 e aceitos = [2].
- Volta 2: pedido = 5, disponivel = 1 (antes); condição (5 > 0 or 5 <= 1) avaliou True porque 5 > 0 é True -> disponivel passou a -4 e aceitos = [2, 5].
- Volta 3: pedido = -1, disponivel = -4 (antes); condição (-1 > 0 or -1 <= -4) avaliou False -> disponivel permaneceu -4 e aceitos = [2, 5].
Causa: uso de `if pedido > 0 or pedido <= disponivel:` em processar_pedidos (em pedidos.py), que aceita qualquer pedido maior que zero independentemente do estoque disponível.
Teste de regressão: test_sequencia_2_5_menos_1_com_3_disponiveis na classe Regressao em test_retirada.py.
Correção: substituir a condição com `or` pelo reaproveitamento de `pode_retirar(disponivel, pedido)` e `saldo_apos_retirada(disponivel, pedido)` importados de retirada.py, sem nenhum breakpoint() no código.
Evidência de que passou: após corrigir pedidos.py, `python -m unittest -v` executou os 6 testes em 0.001s e todos passaram (OK), incluindo test_sequencia_2_5_menos_1_com_3_disponiveis, e `python pedidos.py` exibiu Aceitos: [2] e Saldo final: 1.