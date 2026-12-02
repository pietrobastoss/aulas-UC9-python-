# Modelo em objetos

## ItemKit
Atributos:
- `nome`: `str` (texto não vazio, não apenas espaços)
- `_quantidade`: `int` (não negativo; exposto apenas para leitura via `@property def quantidade`)

Métodos:
- `__init__(self, nome, quantidade)`: valida e inicializa nome e quantidade inicial
- `retirar(self, quantidade)`: valida antes de alterar, subtrai do saldo disponível e devolve a quantidade restante
- `__repr__(self)`: retorna representação legível como `ItemKit('Cabo', 3)`

Invariantes:
- `nome` deve ser string não vazia (`not isinstance(nome, str)` ou `not nome.strip()` levanta `ValueError`)
- `quantidade` na criação deve ser `int` positivo (`type(x) is int and x > 0`, recusando `bool`, floats, strings, zero e negativos com `QuantidadeInvalida`)
- `retirar(quantidade)` valida antes de subtrair; se a quantidade for inválida ou maior que o disponível, levanta `QuantidadeInvalida` sem modificar `_quantidade`
- `quantidade` não possui setter público, evitando alteração direta indevida

## Kit
Atributos:
- `nome`: `str` (texto não vazio)
- `_itens`: `list[ItemKit]` (lista interna própria de cada instância)

Métodos:
- `__init__(self, nome)`: valida o nome e inicializa a lista `_itens` daquela instância
- `adicionar(self, nome, quantidade)`: cria e valida um `ItemKit`, adiciona ao `_itens` deste kit e retorna o próprio objeto criado
- `total(self)`: retorna a soma das quantidades atuais dos itens deste kit
- `@property def itens(self)`: retorna `tuple(self._itens)` para impedir mutação externa direta da lista

Invariantes:
- `nome` do kit deve ser string não vazia (`ValueError` caso contrário)
- Cada instância possui sua própria lista `_itens` (criada no `__init__`, nunca compartilhada no corpo da classe)
- Todo item dentro de `_itens` é um `ItemKit` válido e só entra via `adicionar`

## Relação
Um Kit tem **0..N** instâncias de ItemKit (composição: cada `Kit` possui e controla seus próprios `ItemKit`, sem herdar de `list`).

## Previsão
| Passo | Kit A (itens, total) | Kit B (itens, total) |
|---|---|---|
| A adiciona Cabo 3 | `[ItemKit('Cabo', 3)]`, total `3` | `[]`, total `0` |
| B adiciona Notebook 2 | `[ItemKit('Cabo', 3)]`, total `3` | `[ItemKit('Notebook', 2)]`, total `2` |
| Cabo de A retira 1 | `[ItemKit('Cabo', 2)]`, total `2` | `[ItemKit('Notebook', 2)]`, total `2` |