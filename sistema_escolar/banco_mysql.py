
"""Gerencia as conexões com o banco de dados MariaDB/MySQL."""

import configparser
from contextlib import contextmanager
from pathlib import Path

import mysql.connector


def ler_config(secao="mysql"):
    """Lê as configurações do banco informado no banco.ini."""
    raiz = Path(__file__).resolve().parent.parent
    caminho_configuracao = raiz / "banco.ini"

    if not caminho_configuracao.is_file():
        raise FileNotFoundError(
            f"Arquivo de configuração não encontrado: {caminho_configuracao}"
        )

    configuracao = configparser.ConfigParser()
    configuracao.read(caminho_configuracao, encoding="utf-8")

    if secao not in configuracao:
        raise ValueError(f"A seção [{secao}] não existe no banco.ini.")

    return configuracao[secao]


def abrir_conexao(secao="mysql"):
    """Abre uma conexão com o banco selecionado."""
    config = ler_config(secao)

    return mysql.connector.connect(
        host=config.get("host", "127.0.0.1"),
        port=config.getint("port", 3306),
        database=config.get("database"),
        user=config.get("user"),
        password=config.get("password"),
    )


@contextmanager
def conexao_mysql(secao="mysql"):
    """Gerencia a conexão e a transação com o banco."""
    conexao = abrir_conexao(secao)

    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()
