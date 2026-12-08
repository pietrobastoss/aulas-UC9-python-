"""Modelo básico de aluno."""


class Aluno:
    def __init__(self, codigo, nome):
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("O código do aluno precisa ser informado.")
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do aluno precisa ser informado.")

        self.codigo = codigo.strip()
        self.nome = nome.strip()

    def __repr__(self):
        return f"Aluno({self.codigo!r}, {self.nome!r})"
