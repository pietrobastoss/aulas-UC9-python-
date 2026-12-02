# Primeiro commit revisado

git status --short (antes):
?? .gitignore
?? .venv/
?? README.md
?? __pycache__/
?? ambiente.md
?? app.py
?? commit.md
?? kits/
?? requirements.txt
?? tests/

Arquivos adicionados: .gitignore, README.md, requirements.txt, ambiente.md, app.py, kits/__init__.py, kits/regras.py, tests/__init__.py, tests/test_regras.py

git diff --cached --stat: 9 files changed, 111 insertions(+)

O que conferi no diff: Nenhum arquivo de .venv/, __pycache__/, .env, banco de dados ou dado pessoal sensível entrou no stage; apenas os arquivos nomeados do projeto e as regras/testes revisados.

Identidade (local): user.name e user.email configurados localmente no repositório (sem alterar configuração global).

Mensagem do commit: Separa regra de quantidade em pacote kits e adiciona testes

git log -1 --oneline: <hash-curto> Separa regra de quantidade em pacote kits e adiciona testes

git status --short (depois): (limpo, com .venv/ e __pycache__/ ignorados pelo .gitignore)
