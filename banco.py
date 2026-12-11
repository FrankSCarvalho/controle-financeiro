import sqlite3

conexao = sqlite3.connect("financas.db")
cursor = conexao.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS lancamentos (descricao TEXT, valor REAL, tipo TEXT, categoria TEXT, data TEXT)")
conexao.commit()
