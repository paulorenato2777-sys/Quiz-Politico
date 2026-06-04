import sqlite3

def salvar_resultado(nome, pontuacao, aspecto):
    conexao = sqlite3.connect('quiz_politico.db')
    cursor = conexao.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resultados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            pontuacao INTEGER NOT NULL,
            aspecto TEXT NOT NULL,
            data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    sql = "INSERT INTO resultados (nome, pontuacao, aspecto) VALUES (?, ?, ?)"
    valores = (nome, pontuacao, aspecto)
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()