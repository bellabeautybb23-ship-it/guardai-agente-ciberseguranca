# Fundamentos de Seguranca

## SQL Injection
Acontece quando o codigo junta o que o usuario digitou direto dentro do SQL.
O atacante consegue mudar o sentido da consulta e entrar sem senha ou vazar dados.

## Como corrigir
- Usar consulta parametrizada (placeholder ? no Python)
- Nunca concatenar string no SQL
- Validar entrada do usuario
- Usar ORM ou prepared statements
- Dar o menor privilegio possivel para o usuario do banco

## Outros cuidados
- Nunca deixar senha no codigo
- Usar hash com salt para salvar senhas
- Manter dependencias atualizadas
- Registrar logs sem expor dados sensiveis
