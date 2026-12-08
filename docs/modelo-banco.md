# Modelo do banco de dados — A06

## Objetivo

Transformar a composição `Curso` → `Disciplina`, que na A05 existia em memória, em duas tabelas relacionadas no SQLite.

## Tabela `curso`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | INTEGER | Chave primária; identifica cada curso |
| `nome` | TEXT | Obrigatório (`NOT NULL`) |

## Tabela `disciplina`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | INTEGER | Chave primária; identifica cada disciplina |
| `curso_id` | INTEGER | Obrigatório e chave estrangeira para `curso(id)` |
| `nome` | TEXT | Obrigatório (`NOT NULL`) |
| `carga_horaria` | INTEGER | Obrigatória e maior que zero (`CHECK`) |

## Cardinalidade

Um curso pode ter zero ou várias disciplinas; cada disciplina pertence a exatamente um curso. É uma relação um-para-muitos (1:N).

## O que aconteceu com a lista de disciplinas?

Na A05, `Curso` mantinha uma lista interna (`_disciplinas`). No banco, essa lista não vira uma coluna com vários valores. A relação muda de lado: cada linha de `disciplina` guarda o `curso_id` que aponta para `curso.id`.

## Por que o identificador importa?

Dois cursos podem ter uma disciplina com o mesmo nome, como “Lógica de Programação”. O `id` da disciplina identifica uma linha específica; por isso, alterações e remoções devem conferir o alvo pelo identificador, não apenas pelo nome.
