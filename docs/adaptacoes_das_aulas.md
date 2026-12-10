# Histórico de Adaptações das Aulas — UC09

Este documento registra como os conteúdos e exemplos desenvolvidos durante as aulas da UC09 foram aproveitados e adaptados para o projeto **Sistema de Gestão Escolar**.

O objetivo é manter um histórico das decisões tomadas durante o desenvolvimento, mostrando como os exercícios apresentados nas aulas foram relacionados ao projeto, quais partes foram modificadas e quais conceitos foram mantidos.

Os registros originais das atividades continuam na pasta `docs/registro/`. Este documento é complementar e reúne as adaptações feitas ao longo da UC09.

---

## Aula 01 — Primeiros passos com Python

**Situação:** Em revisão.

A aula faz parte da introdução à programação com Python.

As adaptações específicas realizadas no projeto ainda precisam ser conferidas com os arquivos e exercícios originais da aula.

---

## Aula 02 — Do pedido ao requisito que vira teste

**Situação:** Conteúdo registrado e conceitos aproveitados no projeto.

O exercício original utilizava um sistema de kits e equipamentos. Foram trabalhados requisitos funcionais, regras de negócio, requisitos de qualidade, critérios de aceitação, rastreabilidade e organização do repositório.

### Adaptações para o Sistema de Gestão Escolar

- O domínio de kits e equipamentos foi substituído pelo contexto de cursos, alunos, professores, disciplinas e matrículas.
- Os requisitos passaram a considerar as operações necessárias para a gestão escolar.
- As regras de negócio foram relacionadas às funcionalidades do sistema.
- A preocupação com requisitos mensuráveis e critérios de aceitação foi mantida.
- Os cuidados com privacidade, finalidade e necessidade dos dados foram considerados na organização das informações.
- A estrutura de organização do projeto foi aproveitada, com separação entre código, documentação, testes e arquivos de configuração.

### Conceitos mantidos

- Requisitos funcionais e requisitos de qualidade.
- Regras de negócio.
- Critérios de aceitação.
- Matriz de rastreabilidade.
- Organização do Git.
- Uso do `.gitignore`.
- Cuidados com dados pessoais e LGPD.

---

## Aula 03 — Prever, rastrear e depurar: a regra antes do código

**Situação:** Conteúdo registrado e conceitos aproveitados no projeto.

O exemplo original trabalhava com retirada de itens de um estoque, verificando se a quantidade solicitada poderia ser retirada sem ultrapassar o saldo disponível.

### Adaptações para o Sistema de Gestão Escolar

O exemplo de retirada de estoque não possui uma equivalência direta no sistema escolar. Por isso, a lógica foi utilizada principalmente como referência para a construção e validação das regras de negócio.

Os conceitos de programação e testes foram aproveitados para validar operações do sistema, como:

- Verificação de dados antes de cadastrar registros.
- Validação de informações obrigatórias.
- Impedimento de valores inválidos.
- Verificação de relacionamentos entre registros.
- Testes de situações válidas e inválidas.

### Conceitos mantidos

- Pseudocódigo antes da implementação.
- Partições de equivalência.
- Testes de valores-limite.
- Depuração.
- Identificação de defeitos.
- Testes de regressão.
- Uso de `assert` e `unittest`.

### Diferença em relação ao exercício original

A lógica de retirada e controle de estoque não foi incorporada diretamente ao sistema escolar, pois não representa uma funcionalidade necessária ao projeto.

---

## Aula 04 — Programação em Python

**Situação:** Em revisão.

Os conteúdos específicos e as adaptações desta aula precisam ser conferidos com o registro original e os arquivos desenvolvidos na época.

---

## Aula 05 — Objetos que protegem as próprias regras

**Situação:** Conteúdo registrado e conceitos aproveitados no projeto.

O exemplo original utilizava as classes `ItemKit` e `Kit`, trabalhando programação orientada a objetos, composição, encapsulamento e validação.

### Adaptações para o Sistema de Gestão Escolar

O modelo de kits e itens foi relacionado ao domínio escolar.

As classes e estruturas do projeto passaram a representar entidades como:

- `Curso`
- `Disciplina`
- `Aluno`
- `Professor`
- `Turma`
- `Matricula`

A ideia de utilizar objetos para representar elementos do sistema foi mantida, mas os atributos e comportamentos foram adaptados às necessidades de cada entidade.

### Conceitos mantidos

- Classes e objetos.
- Construtor `__init__`.
- Uso de `self`.
- Encapsulamento.
- Propriedades com `@property`.
- Composição.
- Validação antes de modificar o estado de um objeto.
- Testes automatizados das classes.

### Diferença em relação ao exercício original

As classes `Kit` e `ItemKit` pertenciam ao exercício de estoque. No projeto escolar, a modelagem passou a representar cursos, disciplinas e demais elementos da gestão escolar.

---

## Aula 06 — Modelagem e operações com banco de dados

**Situação:** Conteúdo desenvolvido no projeto.

A atividade trabalhou a estruturação de um banco de dados e a execução de comandos SQL.

### Adaptações para o Sistema de Gestão Escolar

O banco de dados de exemplo foi adaptado para o contexto escolar.

Foram criadas estruturas para representar cursos e disciplinas, com seus respectivos relacionamentos.

As tabelas principais trabalhadas nessa etapa incluem:

- `curso`
- `disciplina`

Também foram utilizados scripts SQL separados para organizar a criação das tabelas, inserção de dados e operações.

### Arquivos relacionados

- `sql/esquema.sql`
- `sql/dados.sql`
- `sql/operacoes.sql`
- `sql/integridade.sql`
- `sql/bonus.sql`

### Conceitos mantidos

- Criação de tabelas.
- Chaves primárias.
- Chaves estrangeiras.
- Relacionamentos.
- Inserção e consulta de dados.
- Atualização e exclusão de registros.
- Integridade referencial.
- Restrições de dados.

---

## Aula 07 — Conexão Python com banco de dados

**Situação:** Conteúdo registrado e adaptado ao projeto.

O exercício original trabalhava a conexão entre Python e SQLite, incluindo controle de transações, `commit`, `rollback` e fechamento de conexões.

### Adaptações para o Sistema de Gestão Escolar

Foi criado o módulo de conexão com o banco de dados, inicialmente utilizando SQLite nos exercícios e posteriormente adaptado para trabalhar com MariaDB.

O projeto passou a utilizar o módulo `sistema_escolar/banco_mysql.py` para centralizar a conexão com o banco.

Também foi implementado o gerenciamento de transações por meio de um gerenciador de contexto.

### Conceitos mantidos

- Abertura e fechamento de conexão.
- Controle de transações.
- `commit` para confirmar alterações.
- `rollback` para desfazer alterações em caso de erro.
- Gerenciador de contexto.
- Testes automatizados.
- Operações em lote.

### Adaptação técnica

O exemplo original utilizava SQLite. Para o projeto, a conexão foi adaptada para MariaDB, utilizando `mysql.connector` e configurações externas ao código-fonte.

---

## Aula 08 — Banco de dados e integração com Python

**Situação:** Conteúdo desenvolvido no projeto.

Nesta etapa, o trabalho avançou na integração com o banco de dados MariaDB e na organização da conexão utilizada pelo sistema.

### Adaptações para o Sistema de Gestão Escolar

- Configuração do MariaDB por meio do XAMPP.
- Utilização da porta 3306.
- Criação e utilização do banco `escola`.
- Criação das tabelas `curso` e `disciplina`.
- Inserção de dados iniciais.
- Configuração da conexão com Python.
- Separação das configurações de acesso ao banco.
- Utilização de um banco separado para testes, chamado `escola_teste`.

### Organização das configurações

O arquivo `banco.ini` mantém as configurações locais de conexão e não deve ser enviado ao Git.

O arquivo `banco.exemplo.ini` serve como modelo para configurar o acesso ao banco em outro ambiente.

### Conceitos mantidos

- Integração entre Python e banco de dados.
- Separação de configurações.
- Organização do código.
- Integridade dos dados.
- Testes utilizando banco separado.

---

## Aula 09 — Atualização e remoção por identificador

**Situação:** Implementação concluída e testes aprovados.

O exemplo original trabalhava com atualização e remoção de registros por identificador, além de operações relacionadas ao controle de estoque.

### Adaptações para o Sistema de Gestão Escolar

As operações foram adaptadas para permitir atualizar e remover cursos e disciplinas por seus identificadores.

Foram implementadas operações de:

- Atualização de cursos.
- Atualização de disciplinas.
- Remoção de disciplinas.
- Remoção de cursos.
- Busca de registros por identificador.
- Consulta de disciplinas relacionadas a um curso.

### Tratamento de erros

- Utilização de `LookupError` para indicar registros inexistentes.
- Verificação do resultado das operações por meio de `rowcount`.
- Tratamento específico da tentativa de remover um curso que ainda possui disciplinas relacionadas.
- Utilização da exceção personalizada `CursoComDisciplinas`.

### Integridade do banco de dados

A restrição de chave estrangeira foi mantida com comportamento `RESTRICT`, impedindo a exclusão de um curso enquanto houver disciplinas relacionadas.

A restrição `CHECK` da carga horária também foi mantida, impedindo valores menores ou iguais a zero.

### O que não foi incorporado

O exercício original também trabalhava operações de estoque, retirada atômica e atualização de saldo.

Essas funcionalidades não foram implementadas no sistema escolar porque não existe uma operação equivalente no escopo atual do projeto. Não foi criado um campo artificial de estoque ou quantidade apenas para reproduzir o exercício.

### Testes realizados

Foram criados testes para verificar as operações do repositório, incluindo situações de sucesso, registros inexistentes, integridade referencial e falhas nas operações.

**Último resultado confirmado:**

- Testes do repositório: 20 aprovados.
- Testes gerais do projeto: 53 aprovados.

---

## Critério para as próximas aulas

A cada nova aula, este documento deverá ser atualizado com:

1. Conteúdo principal trabalhado.
2. Exemplo original apresentado pelo professor.
3. Adaptação realizada para o Sistema de Gestão Escolar.
4. Conceitos aproveitados sem alterações.
5. Funcionalidades que não foram incorporadas e o motivo.
6. Arquivos criados ou modificados.
7. Testes realizados e resultados confirmados.

As adaptações devem representar o que realmente foi desenvolvido no projeto, sem registrar como concluída uma implementação que ainda não foi realizada.

---

## Observação

Este documento é um histórico complementar. Os registros originais das aulas devem ser preservados na pasta `docs/registro/`, sem serem substituídos por este arquivo.

As aulas marcadas como "em revisão" precisam ser conferidas com seus respectivos materiais antes de serem consideradas documentadas.