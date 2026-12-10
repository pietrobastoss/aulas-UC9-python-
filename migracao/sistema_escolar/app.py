"""Demonstração em terminal dos modelos e regras do projeto.

A interface gráfica Tkinter será desenvolvida na etapa correspondente da UC09.
"""

from sistema_escolar.modelos import Aluno, Curso, Professor
from sistema_escolar.servicos.consultas import listar_alunos_ativos
from sistema_escolar.servicos.matriculas import processar_solicitacoes


def main():
    print("=== Sistema de Gestão Escolar ===")

    curso = Curso("Desenvolvimento de Sistemas")
    curso.adicionar_disciplina("Lógica de Programação", 60)
    curso.adicionar_disciplina("Banco de Dados", 80)

    professor = Professor("P001", "Marina Souza", "Programação")
    aluno = Aluno("A001", "João da Silva")

    alunos = [
        {"nome": aluno.nome, "ativo": True},
        {"nome": "Ana Lima", "ativo": False},
        {"nome": "Carlos Mendes", "ativo": True},
    ]

    vagas_restantes, solicitacoes_aceitas = processar_solicitacoes(
        3, [2, 5, -1]
    )

    print(f"Curso: {curso.nome}")
    print("Disciplinas:")
    for disciplina in curso.disciplinas:
        print(f"- {disciplina.nome}: {disciplina.carga_horaria}h")
    print(f"Carga horária total: {curso.total_carga_horaria()}h")
    print(f"Professor responsável (exemplo): {professor.nome}")
    print("Alunos ativos:", listar_alunos_ativos(alunos))
    print("Solicitações aceitas:", solicitacoes_aceitas)
    print("Vagas restantes:", vagas_restantes)


if __name__ == "__main__":
    main()
