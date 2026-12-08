"""Modelo de disciplina.""" 

from sistema_escolar.servicos.validacoes import (
    validar_inteiro_positivo,
    validar_texto_obrigatorio,
)


class Disciplina:
    def __init__(self, nome, carga_horaria):
        self.nome = validar_texto_obrigatorio(nome, "nome da disciplina")
        self.carga_horaria = validar_inteiro_positivo(
            carga_horaria, "carga horária"
        )

    def __repr__(self):
        return f"Disciplina({self.nome!r}, {self.carga_horaria!r})"
