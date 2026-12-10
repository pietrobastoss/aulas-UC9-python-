"""Modelo básico de professor."""


class Professor:
    def __init__(self, codigo, nome, area):
        for campo, valor in (
            ("código", codigo),
            ("nome", nome),
            ("área", area),
        ):
            if not isinstance(valor, str) or not valor.strip():
                raise ValueError(f"O {campo} do professor precisa ser informado.")

        self.codigo = codigo.strip()
        self.nome = nome.strip()
        self.area = area.strip()

    def __repr__(self):
        return f"Professor({self.codigo!r}, {self.nome!r}, {self.area!r})"
