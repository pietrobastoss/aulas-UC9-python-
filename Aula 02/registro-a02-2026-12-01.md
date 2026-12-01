# Registro A02 — Do pedido ao requisito que vira teste

Aluno: Pietro
Turma: TDS
Data da aula: 2026-12-01
Exportado em: 01/12/2026, 19:46:45

## Respostas (15 de 15 registradas)

1. O cliente pediu "sistema rápido" e ainda não disse quanto. O que a equipe registra?
   Resposta do aluno: Um RQ com o que medir e a condição, marcado como a confirmar, e a pergunta ao cliente no backlog
2. A planilha do cliente traz uma coluna com o e-mail do responsável, mas nenhuma história usa esse dado. Segundo o princípio da necessidade, o que fazer?
   Resposta do aluno: Deixar a coluna fora do sistema e perguntar ao cliente se existe uma finalidade para ela
3. Um arquivo com dados reais entrou em um commit. A equipe acrescenta o nome dele ao .gitignore. O que aconteceu com o histórico?
   Resposta do aluno: O arquivo continua nos commits anteriores; é preciso limpar o histórico e tratar o vazamento
4. Uma regra ainda não confirmada aparece como proposta, com o impacto da resposta, e virou uma tarefa "perguntar ao cliente" no backlog.
   Resposta do aluno: Não é problema
5. O cliente mudou a RN01, e a equipe não sabe quais testes precisam mudar, porque nenhum teste cita a regra que verifica.
   Resposta do aluno: É problema
6. Para testar a importação, a dupla usa valores como operador1@exemplo.test e 000.000.000-00.
   Resposta do aluno: Não é problema
7. Para fazer um teste passar mais rápido, a dupla altera a asserção do critério CA-P02 em vez de corrigir o código.
   Resposta do aluno: É problema
8. A equipe registra "o sistema será seguro" como único requisito de segurança.
   Resposta do aluno: É problema
9. O arquivo kits.db gerado pelos testes aparece no git status como novo, e a dupla acrescenta *.db ao .gitignore antes do primeiro commit.
   Resposta do aluno: Não é problema
10. RQ01 não diz o que medir, em que condição nem o limite; não há como aceitar ou recusar.
   Resposta do aluno: É problema real
11. Falta o critério de fronteira da RN01: pedir exatamente o disponível.
   Resposta do aluno: É problema real
12. Os critérios deveriam estar em inglês (Given/When/Then) para serem válidos.
   Resposta do aluno: Não é problema
13. .venv/ e kits.db aparecem como novos; sem entrada no .gitignore, um git add . os colocaria no histórico.
   Resposta do aluno: É problema real
14. A linha .env é desnecessária, porque o projeto ainda não tem senhas.
   Resposta do aluno: Não é problema
15. README.md não deveria entrar no repositório; documentação fica fora do Git.
   Resposta do aluno: Não é problema

## Situações marcadas para discussão

Nenhuma situação marcada.

## Registros da prática

unittest rodou com os testes originais + CA-P06 (dado pessoal em observação longa), todos passando (OK). Em dados-recebidos.csv, colunas sem finalidade: ['responsavel_email', 'observacao']; linhas com dado pessoal: [1, 3].
(organizacao.md e pasta projeto-kits): antes do git init, git rev-parse --show-toplevel retornou erro por não estar em repositório Git; criadas estrutura (README.md, docs/, src/, tests/, .gitignore) e regras (.venv/, __pycache__/, *.db, .env, dados-reais/); git init executado e git status --short mostrou ?? .gitignore e ?? README.md. Sem commit ou push nesta aula.

## Minha reflexão

Separar requisitos funcionais, regras de negócio, requisitos de qualidade mensuráveis e critérios em Dado/Quando/Então evita suposições escondidas e deixa claro o que depende do cliente. Aplicar finalidade e necessidade (LGPD) ajuda a não trazer colunas extras ou dados pessoais sem propósito, e manter .gitignore configurado antes do primeiro commit evita enviar caches, bancos locais, variáveis sensíveis ou dados reais.

## Rascunhos editados no Atelier

### requisitos.md

# Requisitos: aplicativo de kits

## Requisitos funcionais
| ID | Descrição | História |
|---|---|---|
| RF01 | Consultar os kits e equipamentos disponíveis com seus respectivos saldos atuais | H1 consultar disponibilidade |
| RF02 | Registrar a saída de itens de um kit ou equipamento para uso no laboratório | H2 registrar saida |
| RF03 | Registrar a devolução de itens e atualizar o saldo disponível | H3 registrar devolucao |

## Regras de negócio
| ID | Regra | Confirmada ou a confirmar (impacto) |
|---|---|---|
| RN01 | A quantidade de saída não pode exceder a quantidade disponível no momento da operação | Confirmada (base do controle de estoque) |
| RN02 | Planilhas importadas só podem incluir campos necessários à finalidade e não devem armazenar dados pessoais como e-mail ou CPF | A confirmar (se o cliente confirmar que e-mail/CPF não entram, mantém-se o bloqueio/alerta; se houver finalidade legítima, exige regra específica e tratamento conforme a LGPD) |

## Requisito de qualidade
| ID | O que medir | Condição | Limite | Estado |
|---|---|---|---|---|
| RQ01 | Tempo de resposta da listagem de kits e equipamentos | Até 1.000 itens na estação do laboratório | Até 2 segundos | A confirmar (proposta; se o limite for menor ou o volume maior, pode exigir ajuste de consulta/índice) |

## Critérios da RN principal
| ID | Dado | Quando | Então | Tipo |
|---|---|---|---|---|
| CA01 | que o item tem 5 unidades disponíveis | registro uma saída de 2 unidades | a saída é aceita e o saldo disponível passa a ser 3 | válido |
| CA02 | que o item tem 3 unidades disponíveis | registro uma saída de 4 unidades | a saída é recusada e o saldo disponível permanece em 3 | recusa |
| CA03 | que o item tem 3 unidades disponíveis | registro uma saída de 3 unidades | a saída é aceita e o saldo disponível passa a ser 0 | fronteira |

## Matriz de rastreabilidade
| Regra | História | Critério | Teste previsto |
|---|---|---|---|
| RN01 | H2 registrar saida | CA01 saída válida (5 disp., pede 2 -> saldo 3) | test_saida_valida_atualiza_saldo |
| RN01 | H2 registrar saida | CA02 saída maior que disponível (3 disp., pede 4 -> recusa) | test_saida_maior_que_disponivel_e_recusada |
| RN01 | H2 registrar saida | CA03 saída igual ao disponível (3 disp., pede 3 -> saldo 0) | test_saida_igual_ao_disponivel_e_aceita |

### privacidade.py

"""A02: verifica se uma planilha recebida traz dados além da finalidade."""
import csv
import re
import sys

NECESSARIOS = {"codigo", "descricao", "quantidade"}
EMAIL = r'[^@\s]+@[^@\s]+\.[^@\s]+'
CPF = r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b'


def campos_sem_finalidade(cabecalho, necessarios):
    """Devolve, na ordem do cabeçalho, as colunas que não estão em necessarios.
    A comparação ignora espaços nas pontas e diferença entre maiúsculas e minúsculas."""
    permitidos = {item.strip().casefold() for item in necessarios}
    return [
        coluna
        for coluna in cabecalho
        if coluna.strip().casefold() not in permitidos
    ]


def parece_dado_pessoal(valor):
    """True se o texto contém algo com formato de e-mail ou de CPF (000.000.000-00)."""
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

"""A02: cada teste vem de um critério de aceite da RN de privacidade. Não altere; acrescente."""
import unittest
from privacidade import NECESSARIOS, campos_sem_finalidade, parece_dado_pessoal


class CamposSemFinalidade(unittest.TestCase):
    # CA-P01: dado um cabeçalho com colunas extras, devolve só as extras, na ordem.
    def test_devolve_colunas_extras_na_ordem(self):
        cabecalho = ["codigo", "email", "descricao", "telefone", "quantidade"]
        self.assertEqual(
            campos_sem_finalidade(cabecalho, NECESSARIOS),
            ["email", "telefone"],
        )

    # CA-P02: maiúsculas e espaços nas pontas não tornam uma coluna necessária em extra.
    def test_ignora_maiusculas_e_espacos(self):
        self.assertEqual(
            campos_sem_finalidade([" Codigo ", "DESCRICAO", "quantidade"], NECESSARIOS),
            [],
        )

    # CA-P03: cabeçalho só com o necessário não gera alerta.
    def test_cabecalho_minimo_nao_gera_alerta(self):
        self.assertEqual(
            campos_sem_finalidade(["codigo", "descricao", "quantidade"], NECESSARIOS),
            [],
        )


class PareceDadoPessoal(unittest.TestCase):
    # CA-P04: e-mail e CPF em qualquer parte do texto são detectados.
    def test_detecta_email_e_cpf(self):
        self.assertTrue(parece_dado_pessoal("operador1@exemplo.test"))
        self.assertTrue(parece_dado_pessoal("conferir com 000.000.000-00"))

    # CA-P05: dados do domínio não geram falso alarme.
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

# Organização do repositório

## Raiz antes do git init
Saída de git rev-parse --show-toplevel:
fatal: not a git repository (or any of the parent directories): .git

## Estrutura criada
```text
projeto-kits/
  README.md          # como executar e testar
  docs/              # requisitos, rastreabilidade, decisões
  src/               # código do aplicativo (a partir da A04)
  tests/             # testes automatizados
  .gitignore         # o que nunca entra no histórico
```

## .gitignore
| Linha | Por que não entra no histórico |
|---|---|
| `.venv/` | Ambiente virtual local de cada máquina; recria-se localmente a partir das dependências e não deve ser versionado. |
| `__pycache__/` | Arquivos de bytecode compilados pelo Python automaticamente; mudam com frequência e não são código-fonte. |
| `*.db` | Arquivos de banco de dados locais gerados durante uso ou testes; evitam versionar estado de banco. |
| `.env` | Arquivo de variáveis de ambiente e segredos local; expor chaves ou credenciais no histórico é risco de segurança. |
| `dados-reais/` | Dados reais ou pessoais não devem entrar no repositório (alinhado à LGPD); além disso, o `.gitignore` não apaga o que já entrou em commit. |

## Depois do git init
Saída de git status --short:
?? .gitignore
?? README.md

## Pendências (Git ausente, permissão, etc.)
Git 2.47.1.windows.1 disponível; nenhuma raiz Git prévia encontrada em projeto-kits. Sem commit ou push nesta aula .
