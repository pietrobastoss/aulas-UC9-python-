"""Consultas simples sobre dados em memória."""


def listar_alunos_ativos(alunos):
    """Devolve os nomes dos alunos ativos, preservando a ordem recebida."""
    return [
        aluno["nome"]
        for aluno in alunos
        if aluno["ativo"] is True
    ]
