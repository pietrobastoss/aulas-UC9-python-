"""Validações reutilizáveis do domínio."""


class QuantidadeInvalida(ValueError):
    """Valor que deveria representar um inteiro positivo."""


def validar_texto_obrigatorio(valor, campo="campo"):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"O campo {campo} precisa ser um texto não vazio.")
    return valor.strip()


def validar_inteiro_positivo(valor, campo="quantidade"):
    if type(valor) is not int or valor <= 0:
        raise QuantidadeInvalida(
            f"{campo.capitalize()} precisa ser um número inteiro positivo."
        )
    return valor


def ler_inteiro_positivo(texto, campo="quantidade"):
    """Converte texto em inteiro positivo ou levanta QuantidadeInvalida."""
    try:
        valor = int(texto)
    except (TypeError, ValueError) as erro:
        raise QuantidadeInvalida(
            f"{texto!r} não é um número inteiro válido para {campo}."
        ) from erro

    return validar_inteiro_positivo(valor, campo)
