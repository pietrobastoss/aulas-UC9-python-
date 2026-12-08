# Arquitetura do aplicativo

## Organização em camadas

| Responsabilidade | Local | Motivo |
|---|---|---|
| Apresentar informações e receber entradas | `sistema_escolar/app.py` (demonstração atual; interface Tkinter será criada na etapa própria) | Evita misturar a apresentação com as regras |
| Aplicar regras de matrícula e validação | `sistema_escolar/servicos/` | Permite testar regras sem abrir interface |
| Representar aluno, professor, curso e disciplina | `sistema_escolar/modelos/` | Mantém os dados e invariantes do domínio |
| Executar SQL e controlar conexão | `banco/` e `sql/` (etapas A06 e A07) | Isola persistência do restante do sistema |
| Verificar comportamento | `tests/` | Permite conferir as regras automaticamente |

## Decisão de arquitetura

**Contexto:** o projeto será desenvolvido ao longo de várias aulas, começando por regras e modelos e adicionando banco e interface depois.

**Decisão:** separar modelos, serviços, apresentação, persistência e testes em pastas próprias.

**Alternativa descartada:** concentrar validação, regras e SQL em um único arquivo.

**Consequência positiva:** as regras podem ser testadas sem interface nem banco.

**Consequência negativa:** há mais arquivos e imports para organizar, mesmo em um projeto pequeno.
