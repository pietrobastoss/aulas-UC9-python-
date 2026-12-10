
"""Programa para buscar disciplinas pelo terminal."""

import argparse

from sistema_escolar.repositorio import buscar_disciplinas


def main():
    parser = argparse.ArgumentParser(
        description="Buscar disciplinas de um curso."
    )

    parser.add_argument(
        "curso_id",
        type=int,
        help="ID do curso"
    )

    parser.add_argument(
        "trecho",
        help="Texto para pesquisar no nome da disciplina"
    )

    args = parser.parse_args()

    disciplinas = buscar_disciplinas(
        args.curso_id,
        args.trecho
    )

    if not disciplinas:
        print("Nenhuma disciplina encontrada.")
        return

    print(f"\nDisciplinas encontradas para o curso {args.curso_id}:")

    for disciplina in disciplinas:
        disciplina_id, nome, carga_horaria = disciplina

        print(
            f"ID: {disciplina_id} | "
            f"Nome: {nome} | "
            f"Carga horária: {carga_horaria}h"
        )


if __name__ == "__main__":
    main()
