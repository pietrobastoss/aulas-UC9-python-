# Modelo em objetos

## Aluno

Atributos:
- `codigo`: identificador textual do aluno.
- `nome`: nome do aluno.

Invariantes:
- Código e nome precisam ser textos não vazios.

## Professor

Atributos:
- `codigo`: identificador textual do professor.
- `nome`: nome do professor.
- `area`: área de atuação.

Invariantes:
- Os três campos precisam ser textos não vazios.

## Disciplina

Atributos:
- `nome`: nome da disciplina.
- `carga_horaria`: inteiro positivo.

Invariantes:
- Nome não pode ser vazio.
- Carga horária deve ser um inteiro positivo; `bool`, `float`, texto, zero e negativos são recusados.

## Curso

Atributos:
- `nome`: nome do curso.
- `_disciplinas`: lista interna de objetos `Disciplina`, criada em cada instância.

Métodos:
- `adicionar_disciplina(nome, carga_horaria)`: cria, valida e adiciona uma disciplina; devolve o objeto criado.
- `total_carga_horaria()`: soma as cargas horárias das disciplinas.
- `disciplinas`: devolve uma tupla para impedir alteração externa da lista interna.

## Relação e composição

Um `Curso` possui zero ou várias `Disciplina` (1:N). A lista é criada dentro de cada instância de `Curso`, evitando compartilhamento entre cursos.

A modelagem relacional desta composição será desenvolvida na Aula 06. A implementação de persistência ainda não está incluída nesta etapa.
