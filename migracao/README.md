# Sistema de Gestão Escolar — UC09

Projeto desktop em desenvolvimento para a UC09, inspirado no PI de Gestão de Cursos e Alunos.

## Objetivo

Construir um único aplicativo, evoluindo o mesmo código conforme as aulas da UC09. O PI original continua independente; este repositório é uma implementação desktop própria, em Python.

## Situação atual

- **Aulas 01 a 05:** conceitos e exercícios anteriores reorganizados em um único domínio escolar.
- **Aula 06:** ainda pendente — modelagem relacional e scripts SQL.
- **Aula 07:** ainda pendente — conexão SQLite, transações e testes do ciclo de conexão.
- **Aula 08:** será feita depois da conclusão das Aulas 06 e 07.
- **Aula 11:** previsão de início da interface gráfica com Tkinter, conforme a sequência do material.

Até a Aula 07, o material do professor trabalha com scripts de terminal e SQLite; não vamos antecipar a interface gráfica.

## Estrutura

```text
sistema-gestao-escolar/
├── sistema_escolar/
│   ├── modelos/
│   ├── servicos/
│   └── app.py
├── tests/
├── docs/
│   ├── registros/
│   ├── requisitos.md
│   ├── arquitetura.md
│   ├── modelo-objetos.md
│   └── roteiro-aulas.md
├── dados/
├── sql/       # reservado para a Aula 06
├── banco/     # reservado para a Aula 07
├── .gitignore
└── requirements.txt
```

## Ambiente

Python 3.12 ou superior. Nesta etapa, o projeto usa apenas a biblioteca padrão do Python.

No PowerShell, a partir da raiz do projeto:

```powershell
python --version
python -m unittest discover -s tests -v
python -m sistema_escolar.app
```

O primeiro comando confere a versão, o segundo executa os testes e o terceiro roda uma demonstração das regras e dos modelos.

## Observações

- Os dados usados nos exemplos são fictícios.
- Não inclua CPF, e-mail ou outros dados pessoais em arquivos de teste sem necessidade e finalidade definidas.
- Arquivos `.db`, ambientes virtuais e caches não devem ser enviados ao Git.
- Não existe banco SQLite implementado ainda nesta versão. Ele será criado na Aula 06 e integrado ao Python na Aula 07.
