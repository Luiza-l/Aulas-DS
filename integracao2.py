import mysql.connector
from mysql.connector import Error

# tente se conectar ao banco
try:
    # substitua pelos seus dados
    connection = mysql.connector.connect(
        host="localhost",
        user="seu_user",  #seu user do mysql
        password="sua senha", #sua senha mysql
        database="seubanco"   #nome do seu banco de dados
    )
    if connection is connected():
        cursor = connection.cursor()
        print("Conectado ao banco de dados MySql!\n")

        # ----------------------------------------------------
        # 1. SELECT com Variável
        # ----------------------------------------------------
        print("--- Exemplo de SELECT com variável ---")

        # a variável que queremos usar no WHERE
        id_para_buscar=2

        # o sql usa %s como placeholder (marcador de lugar)
        sql_select_query="SELECT nome, email FROM sua_tabela WHERE id = %s"

        # Executamos, passando a variável como uma TUPLA
        cursor.execute(sql_select_query, (id_para_buscar,))
        
        # Pega o primeiro resultado
        resultado = cursor.fetchone() 
        
        if resultado:
            print(f"Usuário encontrado (ID {id_para_buscar}): {resultado}")
        else:
            print(f"Nenhum usuário encontrado com o ID {id_para_buscar}.")
            
        print("-" * 20)

        # ----------------------------------------------------
        # 2. INSERT com Input do Usuário
        # ----------------------------------------------------
        print("\n--- Exemplo de INSERT com Input ---")
        
        # Pegando dados do usuário
        nome_input = input("Digite o nome do novo usuário: ")
        email_input = input("Digite o email do novo usuário: ")
        
        # O SQL usa %s para cada variável
        sql_insert_query = "INSERT INTO sua_tabela (nome, email) VALUES (%s, %s)"           
        
        # Os valores que queremos inserir
        valores_para_inserir = (nome_input, email_input)
        
        # Executamos o INSERT
        cursor.execute(sql_insert_query, valores_para_inserir)
        
        # !! ESSENCIAL para INSERT/UPDATE/DELETE !!
        # Confirma (salva) a transação no banco
        connection.commit() 
        
        print(f"\n✨ Usuário '{nome_input}' inserido com sucesso!")
        print(f"ID do novo registro: {cursor.lastrowid}")


except Error as e:
    print(f"Erro ao conectar ou executar a query: {e}")

finally:
    # Garante que a conexão seja sempre fechada
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("\nConexão com o MySQL foi fechada.")