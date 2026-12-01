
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