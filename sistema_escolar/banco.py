
"""Gerencia a conexão com o banco de dados do Sistema Escolar."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path


def caminho_banco():
    """Retorna o caminho do banco na pasta dados do projeto."""
    raiz = Path(__file__).resolve().parent.parent
    return raiz / "dados" / "aula06.db"


def abrir(caminho):
    """Abre uma conexão existente e ativa as chaves estrangeiras."""
    caminho = Path(caminho)

    if not caminho.is_file():
        raise FileNotFoundError(
            f"Banco de dados não encontrado: {caminho}"
        )

    conexao = sqlite3.connect(caminho)
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao


@contextmanager
def conexao_banco(caminho=None):
    """Controla a gravação, o desfazimento e o fechamento da conexão."""
    if caminho is None:
        caminho = caminho_banco()

    conexao = abrir(caminho)

    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()
