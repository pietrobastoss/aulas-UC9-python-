# Requisitos: aplicativo de kits

## Requisitos funcionais
| ID | Descrição | História |
|---|---|---|
| RF01 | Consultar os kits e equipamentos disponíveis com seus respectivos saldos atuais | H1 consultar disponibilidade |
| RF02 | Registrar a saída de itens de um kit ou equipamento para uso no laboratório | H2 registrar saida |
| RF03 | Registrar a devolução de itens e atualizar o saldo disponível | H3 registrar devolucao |

## Regras de negócio
| ID | Regra | Confirmada ou a confirmar (impacto) |
|---|---|---|
| RN01 | A quantidade de saída não pode exceder a quantidade disponível no momento da operação | Confirmada (base do controle de estoque) |
| RN02 | Planilhas importadas só podem incluir campos necessários à finalidade e não devem armazenar dados pessoais como e-mail ou CPF | A confirmar (se o cliente confirmar que e-mail/CPF não entram, mantém-se o bloqueio/alerta; se houver finalidade legítima, exige regra específica e tratamento conforme a LGPD) |

## Requisito de qualidade
| ID | O que medir | Condição | Limite | Estado |
|---|---|---|---|---|
| RQ01 | Tempo de resposta da listagem de kits e equipamentos | Até 1.000 itens na estação do laboratório | Até 2 segundos | A confirmar (proposta; se o limite for menor ou o volume maior, pode exigir ajuste de consulta/índice) |

## Critérios da RN principal
| ID | Dado | Quando | Então | Tipo |
|---|---|---|---|---|
| CA01 | que o item tem 5 unidades disponíveis | registro uma saída de 2 unidades | a saída é aceita e o saldo disponível passa a ser 3 | válido |
| CA02 | que o item tem 3 unidades disponíveis | registro uma saída de 4 unidades | a saída é recusada e o saldo disponível permanece em 3 | recusa |
| CA03 | que o item tem 3 unidades disponíveis | registro uma saída de 3 unidades | a saída é aceita e o saldo disponível passa a ser 0 | fronteira |

## Matriz de rastreabilidade
| Regra | História | Critério | Teste previsto |
|---|---|---|---|
| RN01 | H2 registrar saida | CA01 saída válida (5 disp., pede 2 -> saldo 3) | test_saida_valida_atualiza_saldo |
| RN01 | H2 registrar saida | CA02 saída maior que disponível (3 disp., pede 4 -> recusa) | test_saida_maior_que_disponivel_e_recusada |
| RN01 | H2 registrar saida | CA03 saída igual ao disponível (3 disp., pede 3 -> saldo 0) | test_saida_igual_ao_disponivel_e_aceita |