# VERSAO VULNERAVEL - SO PARA ESTUDO, NAO USAR EM PRODUCAO
# Problema: monta o SQL juntando o que o usuario digitou
# Ataque de exemplo: no login digitar ' OR '1'='1
# Isso faz o banco liberar o acesso sem senha.

# query = "SELECT * FROM usuarios WHERE login = '" + login + "' AND senha = '" + senha + "'"

# VERSAO CORRIGIDA - CONSULTA PARAMETRIZADA
import sqlite3

def login_seguro(login, senha):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    # O ? impede que o que o usuario digitou vire comando SQL
    cursor.execute("SELECT * FROM usuarios WHERE login = ? AND senha = ?", (login, senha))
    usuario = cursor.fetchone()
    conexao.close()
    return usuario

print("Login corrigido com consulta parametrizada - SQL Injection mitigado")
