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
# 1º Merge:
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatório com merge:")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())

# Jeito mais curto:
df_produtos = pd.read_csv('vendas_produtos.csv') # ou pd.read_sql_query('SELECT * FROM produtos', conexao)
# 2º merge: resultado anterior + produtos
df_unido = pd.merge(df_unido, df_produtos, on='id_produto', how='inner', suffixes=('_cliente', '_produto'))

print(df_unido[['nome_cliente', 'nome_produto', 'valor_total']].head())

# Jeito mais fácil:
query_3_tabelas = '''
    SELECT c.nome AS cliente, pr.nome AS produto, p.valor_total
    FROM pedidos p
    JOIN clientes c  ON p.id_cliente = c.id_cliente
    JOIN produtos pr ON p.id_produto = pr.id_produto
    LIMIT 5;
'''

df_3_tabelas = pd.read_sql_query(query_3_tabelas, conexao)
print("\nRelatório 3 Tabelas (SQLite):")
print(df_3_tabelas)

# Desafio 1
# Clientes com pedidos acima de R$1000,00
query_1000 = '''
    SELECT c.nome, p.data_pedido, p.valor_total
    FROM pedidos p
    JOIN clientes c ON p.id_cliente = c.id_cliente
    WHERE p.valor_total > 1000
    ORDER BY p.valor_total DESC;
'''

df_maior_1000 = pd.read_sql_query(query_1000, conexao)
print("\nResultado de pedidos acima de 1000,00")
print(df_maior_1000)

# Desafio 2
# Top Clientes por total gasto
query_total_gasto = '''
    SELECT c.nome SUM(p.valor_total) AS total_gasto
    FROM pedidos p
    JOIN clientes c ON p.id_cliente = c.id_cliente
    GROUP BY c.nome
    ORDER BY total_gasto DESC
    LIMIT 5;
'''

df_total_gasto = pd.read_sql_query(query_total_gasto, conexao)
print("\nResultado de clientes que mais gastaram")
print(df_maior_1000)

# Desafio 3
# Faturamento por Categoria
query_faturamento = '''
    SELECT pr.categoria SUM(p.valor_total) AS faturamento
    FROM pedidos p
    JOIN produtos pr ON p._id_produto = pr.id_produto
    GROUP BY pr.categoria
    ORDER BY faturamento DESC;
'''
df_faturamento_categoria = pd.read_sql_query(query_faturamento, conexao)
print("\nResultado de faturamento por categoria:")
print(df_faturamento_categoria)
