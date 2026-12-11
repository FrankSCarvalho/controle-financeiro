import sqlite3

conexao = sqlite3.connect("financas.db")
cursor = conexao.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS lancamentos (descricao TEXT, valor REAL, tipo TEXT, categoria TEXT, data TEXT)")
conexao.commit()


def inserir_lancamento(descricao, valor, tipo, categoria, data):
    cursor.execute("INSERT INTO lancamentos VALUES (?, ?, ?, ?, ?)", (descricao, valor, tipo, categoria, data))
    conexao.commit()


def listar_lancamentos():
    cursor.execute("SELECT * FROM lancamentos")
    return cursor.fetchall()


def filtrar_por_categoria(categoria):
    cursor.execute("SELECT * FROM lancamentos WHERE categoria = ?", (categoria,))
    return cursor.fetchall()


def total_por_categoria(categoria):
    cursor.execute("SELECT SUM(valor) FROM lancamentos WHERE categoria = ?", (categoria,))
    return cursor.fetchone()[0]


def calcular_saldo():
    cursor.execute("SELECT SUM(valor) FROM lancamentos WHERE tipo = 'Entrada'")
    entradas = cursor.fetchone()[0] or 0
    cursor.execute("SELECT SUM(valor) FROM lancamentos WHERE tipo = 'Saída'")
    saidas = cursor.fetchone()[0] or 0
    return entradas - saidas
