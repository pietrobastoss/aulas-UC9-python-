# Sistema de Gestão Escolar — UC09

Projeto desktop em desenvolvimento para a UC09, inspirado no PI de Gestão de Cursos e Alunos.

## Objetivo

Construir um único aplicativo, evoluindo o mesmo código conforme as aulas da UC09. O PI original continua independente; este repositório é uma implementação desktop própria, em Python.

## Situação atual

- **Aulas 01 a 05:** conceitos e exercícios anteriores reorganizados em um único domínio escolar.
- **Aula 06:** concluída — modelagem relacional, criação das tabelas `curso` e `disciplina`, relacionamentos e scripts SQL.
- **Aula 07:** em andamento — conexão SQLite com Python, controle de transações, `commit`, `rollback` e fechamento de conexão. Os seis testes automatizados do módulo de banco passaram.
- **Aula 08:** será desenvolvida após a conclusão da Aula 07.
- **Aula 11:** previsão de início da interface gráfica com Tkinter, conforme a sequência do material.

Até a Aula 07, o material trabalha com scripts de terminal e SQLite. A interface gráfica não será antecipada.

## Estrutura

```text
sistema-gestao-escolar/
├── sistema_escolar/
│   ├── modelos/
│   ├── servicos/
│   ├── app.py
│   └── banco.py
├── tests/
│   ├── test_banco.py
│   ├── test_ciclo_a07.py
│   ├── test_rollback_a07.py
│   └── ...
├── docs/
│   ├── registros/
│   ├── requisitos.md
│   ├── arquitetura.md
│   ├── modelo-objetos.md
│   ├── modelo-banco.md
│   └── roteiro-aulas.md
├── dados/
│   └── aula06.db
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

Cada disciplina pertence a um curso, por meio da chave estrangeira `curso_id`.

O arquivo do banco utilizado nos exercícios está em `dados/aula06.db`.

A conexão é gerenciada pelo módulo `sistema_escolar/banco.py`, que centraliza:

- A localização do arquivo do banco.
- A abertura da conexão.
- A ativação das chaves estrangeiras.
- A confirmação das operações com `commit`.
- O cancelamento das operações com `rollback` em caso de erro.
- O fechamento da conexão.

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

## Observações

- Os dados utilizados nos exemplos são fictícios.
- Não inclua CPF, e-mail ou outros dados pessoais em arquivos de teste sem necessidade e finalidade definidas.
- Arquivos `.db`, ambientes virtuais e caches não devem ser enviados ao Git.
- O banco SQLite é criado e utilizado durante as atividades das Aulas 06 e 07.
- O projeto será ampliado gradualmente, acompanhando a sequência do material da UC09.
