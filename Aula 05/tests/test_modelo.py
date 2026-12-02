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