# Evolução do projeto pela UC09

O repositório deixa de ter uma pasta de código para cada aula. As aulas passam a acrescentar capacidades ao mesmo sistema.

| Aula | Conteúdo aplicado ao projeto | Situação |
|---|---|---|
| A01 | Diagnóstico e consulta de alunos ativos; testes | Reorganizado |
| A02 | Requisitos, critérios, privacidade e análise de dados fictícios | Reorganizado |
| A03 | Pseudocódigo, regra de vagas, limites e teste de regressão | Reorganizado |
| A04 | Módulos, validações, exceções e organização do projeto | Reorganizado |
| A05 | POO, classes e composição Curso–Disciplina | Reorganizado |
| A06 | Modelo relacional, tabelas, chaves estrangeiras, restrições e SQL essencial | Concluída |
| A07 | Conexão SQLite, gerenciamento de transações, commit, rollback, fechamento e testes automatizados | Concluída |
| A08 | Inserção e consultas parametrizadas; seguir o banco exigido no material | Próxima etapa |

## Nota sobre as adaptações

Os exercícios originais usavam exemplos de kits e equipamentos. O conteúdo foi adaptado para o domínio escolar: consulta de alunos, privacidade de dados, controle de vagas e composição de cursos e disciplinas.

Nas Aulas 06 e 07, os conceitos de modelagem relacional, SQL e conexão com banco de dados também foram adaptados para o domínio escolar, utilizando as tabelas `curso` e `disciplina`.

A adaptação mantém os conceitos trabalhados, mas os registros originais das práticas foram preservados em `docs/registros/` como histórico.

## Validação da Aula 07

- Caminho do banco calculado com `pathlib`.
- Conexão SQLite com ativação das chaves estrangeiras.
- Gerenciamento da conexão com `contextmanager`.
- Confirmação das operações com `commit`.
- Desfazimento das operações com `rollback`.
- Fechamento da conexão mesmo em caso de erro.
- Testes automatizados do módulo de banco: 6 aprovados.
- Testes gerais do projeto: 33 aprovados.
- Demonstração de cadastro em lote com rollback confirmado.
