"""Verificações didáticas de minimização de dados em arquivos CSV."""

import re

EMAIL = r"[^@\s]+@[^@\s]+\.[^@\s]+"
CPF = r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"

CAMPOS_NECESSARIOS = {"codigo", "nome", "curso"}


def campos_sem_finalidade(cabecalho, necessarios=CAMPOS_NECESSARIOS):
    """Retorna colunas que não estão na lista de campos necessários."""
    permitidos = {item.strip().casefold() for item in necessarios}
    return [
        coluna
        for coluna in cabecalho
        if coluna.strip().casefold() not in permitidos
    ]


def parece_dado_pessoal(valor):
    """Detecta formatos de e-mail ou CPF no texto recebido."""
    if valor is None:
        return False
    texto = str(valor)
    return bool(re.search(EMAIL, texto) or re.search(CPF, texto))
