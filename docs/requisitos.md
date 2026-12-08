# Requisitos — Sistema de Gestão Escolar

## Objetivo

Desenvolver um aplicativo desktop para apoiar a gestão de cursos, disciplinas, professores, alunos, turmas e matrículas. Esta é uma aplicação independente do PI original, embora utilize o mesmo contexto de negócio.

## Requisitos funcionais iniciais

| ID | Descrição | História |
|---|---|---|
| RF01 | Consultar alunos cadastrados e identificar os ativos | Como secretaria, quero consultar alunos para acompanhar os registros |
| RF02 | Cadastrar e consultar cursos | Como secretaria, quero manter os cursos para organizar a oferta |
| RF03 | Associar disciplinas a um curso | Como coordenação, quero organizar as disciplinas de cada curso |
| RF04 | Cadastrar professores | Como secretaria, quero manter os dados básicos dos professores |
| RF05 | Organizar turmas e controlar vagas | Como secretaria, quero acompanhar a capacidade de cada turma |
| RF06 | Registrar matrículas respeitando as vagas disponíveis | Como secretaria, quero matricular alunos sem ultrapassar a capacidade |

## Regras de negócio iniciais

| ID | Regra | Situação |
|---|---|---|
| RN01 | A quantidade de vagas solicitada não pode ser maior que as vagas disponíveis | Regra adotada para o exercício |
| RN02 | Carga horária e quantidade de vagas devem ser inteiros positivos | Regra adotada |
| RN03 | Um curso pode possuir várias disciplinas; cada disciplina cadastrada na composição pertence àquele curso | Regra de modelagem inicial |
| RN04 | Dados pessoais só devem ser coletados quando houver finalidade definida | Princípio de minimização; campos finais precisam ser validados com o professor/escopo do PI |

## Critérios de aceite da regra de matrícula

| ID | Dado | Quando | Então | Tipo |
|---|---|---|---|---|
| CA01 | Há 3 vagas disponíveis | Solicito 2 vagas | A solicitação é aceita e restam 1 | Válido |
| CA02 | Há 3 vagas disponíveis | Solicito 4 vagas | A solicitação é recusada e restam 3 | Recusa |
| CA03 | Há 3 vagas disponíveis | Solicito exatamente 3 vagas | A solicitação é aceita e restam 0 | Fronteira |
| CA04 | Há 0 vagas disponíveis | Solicito 1 vaga | A solicitação é recusada e restam 0 | Limite |

## Requisito de qualidade

| ID | O que medir | Condição | Limite | Estado |
|---|---|---|---|---|
| RQ01 | Tempo de resposta das consultas | A definir quando houver banco e volume de dados | A confirmar | Pendente de validação |

## Privacidade

Os exemplos utilizam dados fictícios. CPF, e-mail e telefone não serão incluídos automaticamente: cada campo precisa ter uma finalidade de uso definida antes de ser incorporado ao sistema.
