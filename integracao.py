import mysql.connector

# conectar ao mysql
conexao = mysql.conector.connect(
    host="localhost",
    user="root",
    password="etecpj159"
)

cursor = conexao.cursor()

#criar banco de dados
cursor.execute("CREATE DATABASE IF NOT EXISTS meu_banco")

# selecionar o banco de dados
cursor.execute("USE meu_banco")

cursor.execute("""
CREATE TABLE IF NOT EXISTS PESSOAL (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL
)
""")

print("Banco e tabela criados com sucesso!")