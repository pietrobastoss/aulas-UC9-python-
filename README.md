# Sistema de Gestão Escolar — UC09

Esse projeto faz parte das atividades da UC09 do curso Técnico em Desenvolvimento de Sistemas, no Senac Tech.

A ideia é desenvolver um sistema de gestão escolar em Python, aproveitando os conhecimentos adquiridos durante as aulas e evoluindo o mesmo projeto aos poucos.

O projeto é inspirado no meu PI de Gestão de Cursos e Alunos, mas é uma implementação própria, desenvolvida para acompanhar os conteúdos da UC09.

## Objetivo do projeto

Desenvolver um sistema para organizar informações de cursos e disciplinas, trabalhando com Python, programação orientada a objetos, banco de dados e, futuramente, interface gráfica.

A proposta é não criar um projeto diferente para cada aula, mas continuar evoluindo o mesmo sistema conforme os conteúdos forem sendo apresentados.

## Situação atual

- **Aulas 01 a 05:** conceitos e exercícios de Python, organização do projeto, validações e programação orientada a objetos.
- **Aula 06:** concluída — modelagem do banco de dados, criação das tabelas, relacionamentos, chaves estrangeiras, restrições e scripts SQL.
- **Aula 07:** concluída — conexão do Python com banco de dados, controle de transações, `commit`, `rollback` e testes automatizados.
- **Aula 08:** concluída — utilização do MariaDB, cadastro e consulta de informações, consultas parametrizadas, proteção contra SQL Injection e testes automatizados.
- **Aula 09:** concluída — atualização e remoção de cursos e disciplinas por identificador, verificação de `rowcount`, tratamento de registros inexistentes, integridade referencial e testes automatizados.

Atualmente, o projeto funciona principalmente pelo terminal. A interface gráfica com Tkinter será desenvolvida nas próximas etapas, seguindo a sequência das aulas.

## Tecnologias utilizadas

- Python 3.12
- MariaDB 10.4.32 (utilizado pelo XAMPP)
- SQLite
- MySQL Connector/Python
- SQL
- Git e GitHub
- Visual Studio Code

## Organização do projeto

A estrutura foi sendo organizada conforme o desenvolvimento das aulas.

```text
aulas-UC9-python-/
│
├── sistema_escolar/
│   ├── modelos/
│   │   ├── aluno.py
│   │   ├── curso.py
│   │   ├── disciplina.py
│   │   └── professor.py
│   │
│   ├── servicos/
│   │   ├── consultas.py
│   │   ├── matriculas.py
│   │   ├── privacidade.py
│   │   └── validacoes.py
│   │
│   ├── app.py
│   ├── banco.py
│   ├── banco_mysql.py
│   └── repositorio.py
│
├── sql/
│   ├── mysql/
│   │   ├── esquema.sql
│   │   └── dados.sql
│   ├── esquema.sql
│   ├── dados.sql
│   ├── operacoes.sql
│   ├── integridade.sql
│   └── bonus.sql
│
├── tests/
│   ├── test_banco.py
│   ├── test_repositorio.py
│   ├── test_modelos.py
│   └── outros testes
│
├── dados/
├── docs/
├── migracao/
├── banco/
│
├── buscar.py
├── banco.exemplo.ini
├── requirements.txt
├── .gitignore
└── README.md
```

Algumas pastas e arquivos foram mantidos de atividades anteriores para preservar o histórico e a evolução do projeto.

## Banco de dados

Durante as aulas anteriores, utilizei SQLite para trabalhar com a criação das tabelas, relacionamentos e operações básicas.

Na Aula 08, passei a utilizar MariaDB, por meio do XAMPP, para continuar o desenvolvimento das operações de cadastro e consulta.

Atualmente, utilizo dois bancos:

- `escola`: banco principal do projeto.
- `escola_teste`: banco separado para executar os testes automatizados.

As principais tabelas trabalhadas nesta etapa são:

- `curso`: armazena os cursos.
- `disciplina`: armazena as disciplinas e sua relação com os cursos.

Cada disciplina pertence a um curso por meio da chave estrangeira `curso_id`.

Os scripts SQL específicos do MariaDB ficam na pasta `sql/mysql/`.

### Conexão com o banco

A conexão com o MariaDB é feita pelo arquivo `sistema_escolar/banco_mysql.py`.

Esse módulo é responsável por ler as configurações, abrir e fechar conexões e controlar as transações.

Também foram implementados os comandos `commit` e `rollback`, para confirmar as operações ou desfazê-las quando ocorre algum erro.

As configurações ficam no arquivo `banco.ini`, que é local e não deve ser enviado ao GitHub.

Para facilitar a configuração em outros computadores, existe o arquivo `banco.exemplo.ini`, que serve apenas como modelo.

**Importante:** os valores desse arquivo são exemplos. Quem utilizar o projeto deverá preencher os dados de acordo com seu próprio MariaDB. Não é necessário utilizar a mesma senha ou o mesmo usuário que utilizo no meu computador.

## Funcionalidades desenvolvidas

Até a Aula 09, o projeto conta com operações para:

- Cadastrar cursos.
- Cadastrar disciplinas vinculadas aos cursos.
- Atualizar cursos pelo ID.
- Atualizar disciplinas pelo ID.
- Remover disciplinas pelo ID.
- Remover cursos sem disciplinas vinculadas.
- Listar disciplinas de um curso.
- Buscar cursos com suas disciplinas.
- Pesquisar disciplinas pelo nome.
- Salvar um curso com suas disciplinas utilizando transação.
- Validar dados e respeitar as restrições do banco.
- Tratar erros e desfazer operações quando necessário.

As consultas utilizam parâmetros SQL, evitando a concatenação direta de valores nas instruções e ajudando a proteger o sistema contra SQL Injection.

Na remoção, a chave estrangeira utiliza a regra `RESTRICT`. Dessa forma, um curso que ainda possui disciplinas não pode ser excluído.

## Aula 09 — Atualização e remoção por identificador

Nesta etapa, foram implementadas operações de atualização e remoção utilizando o identificador dos registros.

O repositório verifica o resultado das operações por meio de `rowcount`. Quando um registro não existe, é lançada uma exceção `LookupError`.

Também foi criada a exceção `CursoComDisciplinas`, utilizada quando ocorre uma tentativa de remover um curso que ainda possui disciplinas vinculadas.

A restrição `CHECK (carga_horaria > 0)` foi mantida, pois uma disciplina precisa ter uma carga horária positiva.

Não foi necessária uma migração de esquema para essa adaptação. O exemplo original da aula trabalha com estoque e retirada de quantidades, mas esse tipo de operação não possui equivalente no domínio escolar atual. Por isso, não foram criados campos ou operações artificiais apenas para reproduzir o exemplo.

## Instalação e execução

Para executar o projeto, é necessário ter Python instalado e um servidor MariaDB configurado.

### 1. Instalar as dependências

Na raiz do projeto, execute:

```powershell
python -m pip install -r requirements.txt
```

### 2. Configurar o banco de dados

Configure o MariaDB e prepare os bancos `escola` e `escola_teste`.

Utilize os scripts SQL disponíveis em `sql/mysql/` para preparar as tabelas e os dados.

Depois, crie seu próprio arquivo `banco.ini`, utilizando `banco.exemplo.ini` como referência e preenchendo os dados da sua conexão.

### 3. Executar os testes

Para executar todos os testes automatizados:

```powershell
python -m unittest discover -s tests -v
```

Para executar somente os testes do repositório:

```powershell
python -m unittest tests.test_repositorio -v
```

Os testes utilizam o banco `escola_teste`, evitando alterações nos dados do banco principal `escola`.

### 4. Pesquisar disciplinas

Também foi criado o arquivo `buscar.py`, que permite pesquisar disciplinas diretamente pelo terminal.

Exemplo:

```powershell
python buscar.py 1 Banco
```

Nesse exemplo, o programa pesquisa disciplinas que contenham a palavra "Banco" no curso de ID 1.

## Testes automatizados

Os testes são utilizados para verificar se as operações estão funcionando corretamente e se os dados são tratados da maneira esperada.

Até a Aula 09, foram implementados testes para:

- Cadastro de cursos e disciplinas.
- Atualização de cursos e disciplinas.
- Remoção de cursos e disciplinas.
- Listagem de disciplinas por curso.
- Busca de cursos com suas disciplinas.
- Salvamento de cursos com várias disciplinas.
- Tratamento de falhas e rollback.
- Validação da carga horária.
- Tratamento de registros inexistentes.
- Busca de textos com apóstrofo.
- Proteção contra tentativas de SQL Injection.
- Integridade referencial e restrições do banco.

**Última verificação:** a suíte completa executou 53 testes, todos aprovados.

```text
Ran 53 tests
OK
```

## Próximas etapas

O projeto continuará sendo desenvolvido conforme o andamento das aulas.

Entre as próximas atividades estão:

- Continuar acompanhando os conteúdos da UC09.
- Melhorar a documentação e a configuração do ambiente.
- Continuar ampliando os testes.
- Avançar para a interface gráfica com Tkinter.
- Integrar as operações do banco com as futuras telas do sistema.

## Documentação das adaptações

As adaptações realizadas nos exemplos das aulas para o contexto do Sistema de Gestão Escolar serão registradas no arquivo:

`docs/ADAPTACOES_DAS_AULAS.md`

A proposta é manter um histórico desde a Aula 01, explicando como os exemplos originais foram aproveitados, modificados ou descartados quando não faziam sentido para o domínio escolar.

## Observações

- Os dados utilizados nos testes e exemplos são fictícios.
- O arquivo `banco.ini` contém configurações locais e não deve ser publicado.
- O arquivo `banco.exemplo.ini` pode ser compartilhado, pois contém apenas valores de referência.
- Arquivos de banco de dados locais, ambientes virtuais e arquivos temporários não devem ser enviados ao GitHub.
- O projeto está em desenvolvimento e será atualizado conforme o avanço das aulas da UC09.


- [Histórico de adaptações das aulas](docs/ADAPTACOES_DAS_AULAS.md)
- Registros originais das atividades: `docs/registro/`