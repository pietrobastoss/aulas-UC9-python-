"""Regras de negócio relacionadas à disponibilidade de vagas."""


def pode_matricular(vagas_disponiveis, solicitadas):
    """Indica se a quantidade solicitada pode ser matriculada."""
    return (
        type(vagas_disponiveis) is int
        and type(solicitadas) is int
        and vagas_disponiveis >= 0
        and solicitadas > 0
        and solicitadas <= vagas_disponiveis
    )


def vagas_apos_matricula(vagas_disponiveis, solicitadas):
    if pode_matricular(vagas_disponiveis, solicitadas):
        return vagas_disponiveis - solicitadas
    return vagas_disponiveis


def processar_solicitacoes(vagas_disponiveis, solicitacoes):
    """Processa solicitações em sequência, sem permitir saldo negativo."""
    aceitas = []
    for solicitada in solicitacoes:
        if pode_matricular(vagas_disponiveis, solicitada):
            vagas_disponiveis = vagas_apos_matricula(
                vagas_disponiveis, solicitada
            )
            aceitas.append(solicitada)
    return vagas_disponiveis, aceitas
