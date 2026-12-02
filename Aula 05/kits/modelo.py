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