# Registro A02 â€” Do pedido ao requisito que vira teste

Aluno: Pietro
Turma: TDS
Data da aula: 2026-12-01
Exportado em: 01/12/2026, 19:46:45

## Respostas (15 de 15 registradas)

1. O cliente pediu "sistema rÃ¡pido" e ainda nÃ£o disse quanto. O que a equipe registra?
   Resposta do aluno: Um RQ com o que medir e a condiÃ§Ã£o, marcado como a confirmar, e a pergunta ao cliente no backlog
2. A planilha do cliente traz uma coluna com o e-mail do responsÃ¡vel, mas nenhuma histÃ³ria usa esse dado. Segundo o princÃ­pio da necessidade, o que fazer?
   Resposta do aluno: Deixar a coluna fora do sistema e perguntar ao cliente se existe uma finalidade para ela
3. Um arquivo com dados reais entrou em um commit. A equipe acrescenta o nome dele ao .gitignore. O que aconteceu com o histÃ³rico?
   Resposta do aluno: O arquivo continua nos commits anteriores; Ã© preciso limpar o histÃ³rico e tratar o vazamento
4. Uma regra ainda nÃ£o confirmada aparece como proposta, com o impacto da resposta, e virou uma tarefa "perguntar ao cliente" no backlog.
   Resposta do aluno: NÃ£o Ã© problema
5. O cliente mudou a RN01, e a equipe nÃ£o sabe quais testes precisam mudar, porque nenhum teste cita a regra que verifica.
   Resposta do aluno: Ã‰ problema
6. Para testar a importaÃ§Ã£o, a dupla usa valores como operador1@exemplo.test e 000.000.000-00.
   Resposta do aluno: NÃ£o Ã© problema
7. Para fazer um teste passar mais rÃ¡pido, a dupla altera a asserÃ§Ã£o do critÃ©rio CA-P02 em vez de corrigir o cÃ³digo.
   Resposta do aluno: Ã‰ problema
8. A equipe registra "o sistema serÃ¡ seguro" como Ãºnico requisito de seguranÃ§a.
   Resposta do aluno: Ã‰ problema
9. O arquivo kits.db gerado pelos testes aparece no git status como novo, e a dupla acrescenta *.db ao .gitignore antes do primeiro commit.
   Resposta do aluno: NÃ£o Ã© problema
10. RQ01 nÃ£o diz o que medir, em que condiÃ§Ã£o nem o limite; nÃ£o hÃ¡ como aceitar ou recusar.
   Resposta do aluno: Ã‰ problema real
11. Falta o critÃ©rio de fronteira da RN01: pedir exatamente o disponÃ­vel.
   Resposta do aluno: Ã‰ problema real
12. Os critÃ©rios deveriam estar em inglÃªs (Given/When/Then) para serem vÃ¡lidos.
   Resposta do aluno: NÃ£o Ã© problema
13. .venv/ e kits.db aparecem como novos; sem entrada no .gitignore, um git add . os colocaria no histÃ³rico.
   Resposta do aluno: Ã‰ problema real
14. A linha .env Ã© desnecessÃ¡ria, porque o projeto ainda nÃ£o tem senhas.
   Resposta do aluno: NÃ£o Ã© problema
15. README.md nÃ£o deveria entrar no repositÃ³rio; documentaÃ§Ã£o fica fora do Git.
   Resposta do aluno: NÃ£o Ã© problema

## SituaÃ§Ãµes marcadas para discussÃ£o

Nenhuma situaÃ§Ã£o marcada.

## Registros da prÃ¡tica

unittest rodou com os testes originais + CA-P06 (dado pessoal em observaÃ§Ã£o longa), todos passando (OK). Em dados-recebidos.csv, colunas sem finalidade: ['responsavel_email', 'observacao']; linhas com dado pessoal: [1, 3].
(organizacao.md e pasta projeto-kits): antes do git init, git rev-parse --show-toplevel retornou erro por nÃ£o estar em repositÃ³rio Git; criadas estrutura (README.md, docs/, src/, tests/, .gitignore) e regras (.venv/, __pycache__/, *.db, .env, dados-reais/); git init executado e git status --short mostrou ?? .gitignore e ?? README.md. Sem commit ou push nesta aula.

## Minha reflexÃ£o

Separar requisitos funcionais, regras de negÃ³cio, requisitos de qualidade mensurÃ¡veis e critÃ©rios em Dado/Quando/EntÃ£o evita suposiÃ§Ãµes escondidas e deixa claro o que depende do cliente. Aplicar finalidade e necessidade (LGPD) ajuda a nÃ£o trazer colunas extras ou dados pessoais sem propÃ³sito, e manter .gitignore configurado antes do primeiro commit evita enviar caches, bancos locais, variÃ¡veis sensÃ­veis ou dados reais.

## Rascunhos editados no Atelier

### requisitos.md

# Requisitos: aplicativo de kits

## Requisitos funcionais
| ID | DescriÃ§Ã£o | HistÃ³ria |
|---|---|---|
| RF01 | Consultar os kits e equipamentos disponÃ­veis com seus respectivos saldos atuais | H1 consultar disponibilidade |
| RF02 | Registrar a saÃ­da de itens de um kit ou equipamento para uso no laboratÃ³rio | H2 registrar saida |
| RF03 | Registrar a devoluÃ§Ã£o de itens e atualizar o saldo disponÃ­vel | H3 registrar devolucao |

## Regras de negÃ³cio
| ID | Regra | Confirmada ou a confirmar (impacto) |
|---|---|---|
| RN01 | A quantidade de saÃ­da nÃ£o pode exceder a quantidade disponÃ­vel no momento da operaÃ§Ã£o | Confirmada (base do controle de estoque) |
| RN02 | Planilhas importadas sÃ³ podem incluir campos necessÃ¡rios Ã  finalidade e nÃ£o devem armazenar dados pessoais como e-mail ou CPF | A confirmar (se o cliente confirmar que e-mail/CPF nÃ£o entram, mantÃ©m-se o bloqueio/alerta; se houver finalidade legÃ­tima, exige regra especÃ­fica e tratamento conforme a LGPD) |

## Requisito de qualidade
| ID | O que medir | CondiÃ§Ã£o | Limite | Estado |
|---|---|---|---|---|
| RQ01 | Tempo de resposta da listagem de kits e equipamentos | AtÃ© 1.000 itens na estaÃ§Ã£o do laboratÃ³rio | AtÃ© 2 segundos | A confirmar (proposta; se o limite for menor ou o volume maior, pode exigir ajuste de consulta/Ã­ndice) |

## CritÃ©rios da RN principal
| ID | Dado | Quando | EntÃ£o | Tipo |
|---|---|---|---|---|
| CA01 | que o item tem 5 unidades disponÃ­veis | registro uma saÃ­da de 2 unidades | a saÃ­da Ã© aceita e o saldo disponÃ­vel passa a ser 3 | vÃ¡lido |
| CA02 | que o item tem 3 unidades disponÃ­veis | registro uma saÃ­da de 4 unidades | a saÃ­da Ã© recusada e o saldo disponÃ­vel permanece em 3 | recusa |
| CA03 | que o item tem 3 unidades disponÃ­veis | registro uma saÃ­da de 3 unidades | a saÃ­da Ã© aceita e o saldo disponÃ­vel passa a ser 0 | fronteira |

## Matriz de rastreabilidade
| Regra | HistÃ³ria | CritÃ©rio | Teste previsto |
|---|---|---|---|
| RN01 | H2 registrar saida | CA01 saÃ­da vÃ¡lida (5 disp., pede 2 -> saldo 3) | test_saida_valida_atualiza_saldo |
| RN01 | H2 registrar saida | CA02 saÃ­da maior que disponÃ­vel (3 disp., pede 4 -> recusa) | test_saida_maior_que_disponivel_e_recusada |
| RN01 | H2 registrar saida | CA03 saÃ­da igual ao disponÃ­vel (3 disp., pede 3 -> saldo 0) | test_saida_igual_ao_disponivel_e_aceita |

### privacidade.py

"""A02: verifica se uma planilha recebida traz dados alÃ©m da finalidade."""
import csv
import re
import sys

NECESSARIOS = {"codigo", "descricao", "quantidade"}
EMAIL = r'[^@\s]+@[^@\s]+\.[^@\s]+'
CPF = r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b'


def campos_sem_finalidade(cabecalho, necessarios):
    """Devolve, na ordem do cabeÃ§alho, as colunas que nÃ£o estÃ£o em necessarios.
    A comparaÃ§Ã£o ignora espaÃ§os nas pontas e diferenÃ§a entre maiÃºsculas e minÃºsculas."""
    permitidos = {item.strip().casefold() for item in necessarios}
    return [
        coluna
        for coluna in cabecalho
        if coluna.strip().casefold() not in permitidos
    ]


def parece_dado_pessoal(valor):
    """True se o texto contÃ©m algo com formato de e-mail ou de CPF (000.000.000-00)."""
    if valor is None:
        return False
    texto = str(valor)
    return bool(re.search(EMAIL, texto) or re.search(CPF, texto))


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        cabecalho = next(leitor)
        linhas = list(leitor)
    colunas = campos_sem_finalidade(cabecalho, NECESSARIOS)
    marcadas = [n for n, linha in enumerate(linhas, 1) if any(parece_dado_pessoal(v) for v in linha)]
    print("Colunas sem finalidade:", "PENDENTE" if colunas is None else colunas)
    print("Linhas com dado pessoal:", marcadas)

### test_privacidade.py

"""A02: cada teste vem de um critÃ©rio de aceite da RN de privacidade. NÃ£o altere; acrescente."""
import unittest
from privacidade import NECESSARIOS, campos_sem_finalidade, parece_dado_pessoal


class CamposSemFinalidade(unittest.TestCase):
    # CA-P01: dado um cabeÃ§alho com colunas extras, devolve sÃ³ as extras, na ordem.
    def test_devolve_colunas_extras_na_ordem(self):
        cabecalho = ["codigo", "email", "descricao", "telefone", "quantidade"]
        self.assertEqual(
            campos_sem_finalidade(cabecalho, NECESSARIOS),
            ["email", "telefone"],
        )

    # CA-P02: maiÃºsculas e espaÃ§os nas pontas nÃ£o tornam uma coluna necessÃ¡ria em extra.
    def test_ignora_maiusculas_e_espacos(self):
        self.assertEqual(
            campos_sem_finalidade([" Codigo ", "DESCRICAO", "quantidade"], NECESSARIOS),
            [],
        )

    # CA-P03: cabeÃ§alho sÃ³ com o necessÃ¡rio nÃ£o gera alerta.
    def test_cabecalho_minimo_nao_gera_alerta(self):
        self.assertEqual(
            campos_sem_finalidade(["codigo", "descricao", "quantidade"], NECESSARIOS),
            [],
        )


class PareceDadoPessoal(unittest.TestCase):
    # CA-P04: e-mail e CPF em qualquer parte do texto sÃ£o detectados.
    def test_detecta_email_e_cpf(self):
        self.assertTrue(parece_dado_pessoal("operador1@exemplo.test"))
        self.assertTrue(parece_dado_pessoal("conferir com 000.000.000-00"))

    # CA-P05: dados do domÃ­nio nÃ£o geram falso alarme.
    def test_dados_do_dominio_nao_sao_pessoais(self):
        for valor in ("EQ-001", "Notebook didatico", "3", "", "lampada fraca"):
            with self.subTest(valor=valor):
                self.assertFalse(parece_dado_pessoal(valor))

    # quando verifico parece_dado_pessoal, entao retorna True.
    def test_detecta_dado_pessoal_em_observacao_longa(self):
        self.assertTrue(
            parece_dado_pessoal("Devolvido por joao.silva@exemplo.test na sexta")
        )
        self.assertTrue(
            parece_dado_pessoal("Retirado sob CPF 123.456.789-01 pelo plantao")
        )

if __name__ == "__main__":
    unittest.main()

### organizacao.md

# OrganizaÃ§Ã£o do repositÃ³rio

## Raiz antes do git init
SaÃ­da de git rev-parse --show-toplevel:
fatal: not a git repository (or any of the parent directories): .git

## Estrutura criada
```text
projeto-kits/
  README.md          # como executar e testar
  docs/              # requisitos, rastreabilidade, decisÃµes
  src/               # cÃ³digo do aplicativo (a partir da A04)
  tests/             # testes automatizados
  .gitignore         # o que nunca entra no histÃ³rico
```

## .gitignore
| Linha | Por que nÃ£o entra no histÃ³rico |
|---|---|
| `.venv/` | Ambiente virtual local de cada mÃ¡quina; recria-se localmente a partir das dependÃªncias e nÃ£o deve ser versionado. |
| `__pycache__/` | Arquivos de bytecode compilados pelo Python automaticamente; mudam com frequÃªncia e nÃ£o sÃ£o cÃ³digo-fonte. |
| `*.db` | Arquivos de banco de dados locais gerados durante uso ou testes; evitam versionar estado de banco. |
| `.env` | Arquivo de variÃ¡veis de ambiente e segredos local; expor chaves ou credenciais no histÃ³rico Ã© risco de seguranÃ§a. |
| `dados-reais/` | Dados reais ou pessoais nÃ£o devem entrar no repositÃ³rio (alinhado Ã  LGPD); alÃ©m disso, o `.gitignore` nÃ£o apaga o que jÃ¡ entrou em commit. |

## Depois do git init
SaÃ­da de git status --short:
?? .gitignore
?? README.md

## PendÃªncias (Git ausente, permissÃ£o, etc.)
Git 2.47.1.windows.1 disponÃ­vel; nenhuma raiz Git prÃ©via encontrada em projeto-kits. Sem commit ou push nesta aula .
