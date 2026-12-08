# Sistema de Gestão Escolar — UC09

Projeto desktop desenvolvido durante a UC09, inspirado no PI de Gestão de Cursos e Alunos.

## Objetivo

Construir um único aplicativo, evoluindo o mesmo código conforme as aulas da UC09. O PI original continua independente; este repositório é uma implementação desktop própria, em Python.

## Situação atual

- **Aulas 01 a 05:** conceitos e exercícios anteriores reorganizados em um único domínio escolar.
- **Aula 06:** concluída — modelagem relacional, criação das tabelas, relacionamentos, restrições e scripts SQL.
- **Aula 07:** concluída — conexão SQLite com Python, controle de transações, `commit`, `rollback`, fechamento de conexão e testes automatizados.
- **Aula 08:** próxima etapa — inserção e consultas parametrizadas, seguindo o banco de dados exigido no material do professor.
- **Aula 11:** previsão de início da interface gráfica com Tkinter, conforme a sequência do material.

Até a Aula 07, o projeto utiliza scripts de terminal e SQLite. A interface gráfica será desenvolvida posteriormente, respeitando a sequência do curso.

## Estrutura

```text
sistema-gestao-escolar/
├── sistema_escolar/
│   ├── modelos/
│   ├── servicos/
│   ├── app.py
│   └── banco.py
├── tests/
├── docs/
│   ├── registros/
│   ├── arquitetura.md
│   ├── modelo-banco.md
│   ├── modelo-objetos.md
│   ├── requisitos.md
│   └── roteiro-aulas.md
├── dados/
├── sql/
│   ├── esquema.sql
│   ├── dados.sql
│   ├── operacoes.sql
│   ├── integridade.sql
│   └── bonus.sql
├── banco/
├── .gitignore
└── requirements.txt
```

## Banco de dados

O projeto utiliza SQLite, com duas tabelas principais nesta etapa:

- `curso`: armazena os cursos.
- `disciplina`: armazena as disciplinas e sua relação com os cursos.

Cada disciplina pertence a um curso por meio da chave estrangeira `curso_id`.

O banco utilizado nas atividades fica em `dados/aula06.db` e é ignorado pelo Git, pois é um arquivo local de desenvolvimento.

A conexão é gerenciada pelo módulo `sistema_escolar/banco.py`, responsável por:

- Localizar o arquivo do banco.
- Abrir a conexão.
- Ativar as chaves estrangeiras.
- Confirmar operações com `commit`.
- Desfazer operações com `rollback` em caso de erro.
- Fechar a conexão corretamente.

## Ambiente

Python 3.12 ou superior. Nesta etapa, o projeto utiliza principalmente a biblioteca padrão do Python, incluindo `sqlite3` e `unittest`.

No PowerShell, a partir da raiz do projeto:

```powershell
python --version
python -m unittest discover -s tests -v
python -m sistema_escolar.app
```

Para executar somente os testes do módulo de banco:

```powershell
python -m unittest tests.test_banco -v
```

## Próximos passos

- Iniciar a Aula 08, trabalhando com inserções e consultas parametrizadas.
- Integrar as novas operações ao banco de dados do projeto.
- Continuar ampliando os testes automatizados.
- Avançar gradualmente para a interface gráfica com Tkinter, conforme o curso.

## Observações

- Os dados utilizados nos exemplos são fictícios.
- Não inclua CPF, e-mail ou outros dados pessoais em arquivos de teste sem necessidade e finalidade definidas.
- Arquivos `.db`, ambientes virtuais e caches não devem ser enviados ao Git.
- O projeto será ampliado gradualmente, acompanhando a sequência do material da UC09.
