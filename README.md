# GuardAI - DIO Agent como Mentor de Ciberseguranca

## Especializacao escolhida
Transformei o DIO Agent no GuardAI, um mentor de ciberseguranca defensiva.
Ele ensina a encontrar e corrigir vulnerabilidades, nunca a atacar sistemas reais.

## Arquivos criados
- `AGENTS.md` - Personalidade e regras do agente
- `skills/vulnerability-analysis/SKILL.md` - Skill de analise de vulnerabilidades
- `knowledge/security-basics.md` - Conhecimento base de seguranca
- `app.py` - Exemplo de login vulneravel e corrigido

## Como rodar no harness
1. Clonar o repositorio
2. Abrir no Hermes / harness do DIO Agent
3. Pedir: "Analise este codigo e me explique a vulnerabilidade"

## Melhoria escolhida
Analise de SQL Injection com correcao por consulta parametrizada.

## Analise da vulnerabilidade
### Onde esta o problema?
No `app.py`, a versao vulneravel monta o SQL assim:
"SELECT * FROM usuarios WHERE login = '" + login + "' AND senha = '" + senha + "'"

### Como seria explorada?
Se no login o usuario digitar `' OR '1'='1`, o SQL fica sempre verdadeiro e o atacante entra sem senha.

### Qual o impacto?
Acesso nao autorizado, vazamento de dados, controle total do banco.

### Como corrigir?
Usar consulta parametrizada:
cursor.execute("SELECT * FROM usuarios WHERE login = ? AND senha = ?", (login, senha))
O `?` faz o banco tratar o que o usuario digitou como dado, nunca como comando.

## Captura da analise
O agente GuardAI identifica a vulnerabilidade, explica o risco e sugere a correcao acima, sempre perguntando antes o objetivo do codigo e o ambiente de execucao.
