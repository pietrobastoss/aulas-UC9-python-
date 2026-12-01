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
