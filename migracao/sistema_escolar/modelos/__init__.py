"""Modelos de domínio do Sistema de Gestão Escolar."""

from .aluno import Aluno
from .professor import Professor
from .disciplina import Disciplina
from .curso import Curso

__all__ = ["Aluno", "Professor", "Disciplina", "Curso"]
