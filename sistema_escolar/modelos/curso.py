"""Modelo de curso, composto por suas disciplinas."""

from sistema_escolar.modelos.disciplina import Disciplina
from sistema_escolar.servicos.validacoes import validar_texto_obrigatorio


class Curso:
    def __init__(self, nome):
        self.nome = validar_texto_obrigatorio(nome, "nome do curso")
        self._disciplinas = []

    @property
    def disciplinas(self):
        """Retorna uma visão imutável da lista interna."""
        return tuple(self._disciplinas)

    def adicionar_disciplina(self, nome, carga_horaria):
        disciplina = Disciplina(nome, carga_horaria)
        self._disciplinas.append(disciplina)
        return disciplina

    def total_carga_horaria(self):
        return sum(disciplina.carga_horaria for disciplina in self._disciplinas)

    def __repr__(self):
        return f"Curso({self.nome!r}, disciplinas={len(self._disciplinas)})"
