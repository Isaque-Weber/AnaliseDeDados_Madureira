import sqlite3
import pandas as pd

# 1. Conecta (ou cria) o banco local vendas_online.db
conexao = sqlite3.connect('vendas_online.db')
cursor = conexao.cursor()

# 1.1 Exclui as tabelas, se existirem antes de criar (se for necessário utilizar)
cursor.execute("DROP TABLE IF EXISTS pedidos;")
cursor.execute("DROP TABLE IF EXISTS clientes;")
cursor.execute("DROP TABLE IF EXISTS produtos;")

# 2. Lê os csv e salva como tabela no SQLite
pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace', index=False)

print("Banco atualizado com clientes, pedidos e produtos.")

query = '''
    SELECT c.nome, p.data_pedido, p.valor_total
    FROM clientes c
    JOIN pedidos p ON c.id_cliente = p.id_cliente
'''

df_resultado = pd.read_sql_query(query, conexao)
print("\nRelatório do Banco SQLite:")
print(df_resultado.head())
# Saída esperada: 0: Ana Silva | 2024-01-10 | 1250.00


# Clentes vem do Banco SQLite, pedidos vem do relatório CSV
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')

# Unindo os dois em um DataFrame pela coluna 'id_cliente'
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatório com merge:")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())