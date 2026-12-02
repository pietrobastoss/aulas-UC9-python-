# Registro A05 — Objetos que protegem as próprias regras

Aluno: Pietro Bastos
Turma: TDS
Data da aula: 2026-12-02
Exportado em: 02/12/2026, 19:41:41

## Respostas (15 de 15 registradas)

1. Em kit_redes.adicionar("Cabo", 3), o que self representa durante a chamada?
   Resposta do aluno: O objeto referenciado por kit_redes
2. Por que Kit guarda objetos ItemKit em vez de herdar de list?
   Resposta do aluno: Um kit tem itens; herdar de list exporia operações como clear e append sem validação
3. Para que serve a property quantidade sem setter em ItemKit?
   Resposta do aluno: Deixa ler, mas obriga qualquer mudança a passar por retirar, que valida e preserva o estado
4. __repr__ mostra ItemKit('Cabo', 3), e a dupla usa isso para ler o estado no depurador.
   Resposta do aluno: Não é problema
5. Kit.itens devolve uma tupla; quem precisa acrescentar um item usa kit.adicionar.
   Resposta do aluno: Não é problema
6. __init__ termina com return self para criar o objeto.
   Resposta do aluno: É problema
7. Uma tela altera item._quantidade diretamente para corrigir um valor digitado errado.
   Resposta do aluno: É problema
8. A lista de itens foi criada no corpo da classe; adicionar ao primeiro kit também altera o segundo.
   Resposta do aluno: É problema
9. retirar faz todas as verificações antes de subtrair; na recusa, a quantidade continua a mesma.
   Resposta do aluno: É problema
10. Herdar de list expõe clear, remove e sort, que o domínio não autoriza.
   Resposta do aluno: É problema real
11. append aceita qualquer objeto, inclusive um que não é ItemKit, e total quebra depois.
   Resposta do aluno: É problema real
12. Uma classe que herda de list não pode ter o atributo nome.
   Resposta do aluno: Não é problema
13. retirar altera o estado antes de validar; na recusa a quantidade já ficou negativa.
   Resposta do aluno: É problema real
14. __init__ aceita nome vazio e quantidade zero, negativa ou texto.
   Resposta do aluno: É problema real
15. O método deveria se chamar get_retirar para seguir a convenção do Python.
   Resposta do aluno: Não é problema

## Situações marcadas para discussão

Nenhuma situação marcada.

## Registros da prática

Modelei ItemKit e Kit com composição e validação antes de alterar o estado, e os testes de test_modelo.py passaram. No kit_legado.py, a lista ficava no corpo da classe, então id(redes.itens) e id(suporte.itens) mostravam a mesma lista em memória; ao passar self.itens = [] para o __init__, cada kit passou a ter seu próprio id() e o teste de regressão passou.

## Minha reflexão

Aprendi na prática como self, @property e validar antes de mudar o estado evitam bug e deixam o objeto mais seguro.

## Rascunhos editados no Atelier

### modelo-objetos.md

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

### modelo.py

"""Modelo do domínio de kits em objetos."""

from kits.regras import QuantidadeInvalida


def _validar_nome(nome):
    if not isinstance(nome, str) or not nome.strip():
        raise ValueError("O nome precisa ser um texto não vazio.")
    return nome


def _validar_quantidade_positiva(quantidade):
    # `type(quantidade) is int` evita que `True`/`False` passem como inteiro positivo.
    if type(quantidade) is not int or quantidade <= 0:
        raise QuantidadeInvalida("A quantidade precisa ser um inteiro positivo.")
    return quantidade


class ItemKit:
    def __init__(self, nome, quantidade):
        self.nome = _validar_nome(nome)
        self._quantidade = _validar_quantidade_positiva(quantidade)

    @property
    def quantidade(self):
        return self._quantidade

    def retirar(self, quantidade):
        qtd = _validar_quantidade_positiva(quantidade)
        if qtd > self._quantidade:
            raise QuantidadeInvalida("Quantidade solicitada acima do disponível.")
        self._quantidade -= qtd
        return self._quantidade

    def __repr__(self):
        return f"ItemKit({self.nome!r}, {self._quantidade!r})"


class Kit:
    def __init__(self, nome):
        self.nome = _validar_nome(nome)
        self._itens = []

    @property
    def itens(self):
        return tuple(self._itens)

    def adicionar(self, nome, quantidade):
        item = ItemKit(nome, quantidade)
        self._itens.append(item)
        return item

    def total(self):
        return sum(item.quantidade for item in self._itens)

### test_modelo.py

"""Testes do modelo em objetos. Rode da raiz: python -m unittest -v"""

import unittest

import kit_legado
from kits.modelo import ItemKit, Kit
from kits.regras import QuantidadeInvalida


class ItemKitTests(unittest.TestCase):
    def test_criacao_e_retirada(self):
        item = ItemKit("Notebook", 2)
        self.assertEqual(item.retirar(1), 1)
        self.assertEqual(item.quantidade, 1)

    def test_retirar_tudo_deixa_zero(self):
        item = ItemKit("Cabo", 3)
        self.assertEqual(item.retirar(3), 0)
        self.assertEqual(item.quantidade, 0)

    def test_nome_e_quantidade_invalidos_na_criacao(self):
        for nome_invalido in ("", "   "):
            with self.assertRaises(ValueError):
                ItemKit(nome_invalido, 1)

        for qtd_invalida in (0, -1, True, False, "2", 1.5):
            with self.assertRaises(QuantidadeInvalida):
                ItemKit("Cabo", qtd_invalida)

    def test_retirada_invalida_nao_altera_quantidade(self):
        item = ItemKit("Cabo", 2)
        for qtd_invalida in (0, -1, 3, True):
            with self.assertRaises(QuantidadeInvalida):
                item.retirar(qtd_invalida)
            self.assertEqual(item.quantidade, 2)

    def test_quantidade_e_somente_leitura(self):
        item = ItemKit("Cabo", 3)
        with self.assertRaises(AttributeError):
            item.quantidade = 10

    def test_repr_item_kit(self):
        item = ItemKit("Cabo", 3)
        self.assertEqual(repr(item), "ItemKit('Cabo', 3)")


class KitTests(unittest.TestCase):
    def test_adicionar_retorna_mesmo_objeto_e_guarda_em_itens(self):
        kit = Kit("Redes")
        criado = kit.adicionar("Cabo", 3)
        self.assertIn(criado, kit.itens)
        self.assertEqual(kit.total(), 3)

    def test_dois_kits_nao_compartilham_itens(self):
        kit_a = Kit("Redes")
        kit_b = Kit("Suporte")
        kit_a.adicionar("Cabo", 3)
        kit_b.adicionar("Notebook", 2)
        kit_a.itens[0].retirar(1)

        self.assertEqual(kit_a.total(), 2)
        self.assertEqual(kit_b.total(), 2)
        self.assertEqual(len(kit_b.itens), 1)
        self.assertEqual(kit_b.itens[0].nome, "Notebook")

    def test_kit_itens_nao_permite_append_por_fora(self):
        kit = Kit("Redes")
        with self.assertRaises(AttributeError):
            kit.itens.append(ItemKit("Cabo", 1))


class Regressao(unittest.TestCase):
    def test_kit_legado_nao_mistura_itens_entre_instancias(self):
        redes = kit_legado.Kit("Redes")
        suporte = kit_legado.Kit("Suporte")
        redes.adicionar("Cabo", 3)
        self.assertEqual(suporte.total(), 0)


if __name__ == "__main__":
    unittest.main()

### kit_legado.py

"""Versão antiga do kit, ainda usada por um relatório. O cliente relatou itens aparecendo no kit errado."""


class Kit:
    def __init__(self, nome):
        self.nome = nome
        self.itens = []

    def adicionar(self, nome, quantidade):
        self.itens.append((nome, quantidade))

    def total(self):
        return sum(quantidade for _, quantidade in self.itens)


if __name__ == "__main__":
    redes = Kit("Redes")
    suporte = Kit("Suporte")
    redes.adicionar("Cabo", 3)
    print("Redes:", redes.total())
    print("Suporte:", suporte.total())