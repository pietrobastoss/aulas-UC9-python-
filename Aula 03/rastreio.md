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
