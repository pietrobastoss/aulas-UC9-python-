# Registro da Aula 07 — Conexão Python com Banco de Dados

## Objetivo

Implementar a conexão entre Python e SQLite, trabalhando o ciclo de conexão, o controle de transações e a integridade dos dados.

## Atividades realizadas

- Criação do módulo `sistema_escolar/banco.py`.
- Definição do caminho do banco utilizando `pathlib`.
- Implementação da abertura de conexão com SQLite.
- Ativação das chaves estrangeiras com `PRAGMA foreign_keys = ON`.
- Criação do gerenciador de contexto `conexao_banco()`.
- Utilização de `commit` para confirmar operações.
- Utilização de `rollback` para desfazer operações quando ocorre uma falha.
- Garantia do fechamento da conexão com `finally`.
- Criação de testes automatizados para verificar o funcionamento do módulo.
- Demonstração de operações em lote com rollback.

## Testes realizados

Foram realizados testes para verificar:

1. Localização correta do banco de dados.
2. Abertura da conexão e ativação das chaves estrangeiras.
3. Gravação de dados com sucesso.
4. Recusa de bancos inexistentes.
5. Desfazimento de operações após uma falha.
6. Fechamento da conexão mesmo quando ocorre um erro.

Também foi realizado um teste de cadastro em lote, no qual uma operação inválida provocou uma falha de chave estrangeira. O rollback desfez a operação anterior, mantendo a quantidade de registros inalterada.

## Resultados

- Testes do módulo de banco: 6 aprovados.
- Testes gerais do projeto: 33 aprovados.
- Cadastro em lote: rollback confirmado.
- Nenhuma falha nos testes automatizados.

## Conclusão

A atividade permitiu entender melhor como Python trabalha junto com um banco de dados SQLite. Consegui implementar a conexão, controlar as transações e testar o que acontece quando uma operação dá certo ou apresenta algum erro.

Um dos pontos mais importantes foi perceber que o rollback consegue desfazer todas as alterações de uma transação, evitando que parte dos dados fique gravada quando acontece uma falha.

Com isso, a etapa de conexão com o banco de dados foi concluída, deixando o projeto preparado para avançar para as próximas atividades da UC09.
