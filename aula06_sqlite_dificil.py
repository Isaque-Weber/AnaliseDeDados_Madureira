import sqlite3
import pandas as pd
import csv

# PASSO 1: Conectar (ou criar) o banco de dados local SQLite 'vendas_online.db'
conexao = sqlite3.connect("vendas_online.db")
cursor = conexao.cursor()

# PASSO 2: Criar a tabela 'produtos' (mesmo SQL do MySQL!)
cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id_produto INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT,
    preco REAL,
    estoque INTEGER
)
""")


# PASSO 3: Importar os 200 produtos do arquivo 'vendas_produtos.csv'
# (Usa INSERT OR REPLACE para poder rodar o script várias vezes sem erro!)
with open("vendas_produtos.csv", "r", encoding="utf-8-sig") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        cursor.execute(
            "INSERT OR REPLACE INTO produtos VALUES (?, ?, ?, ?, ?)",
            (
                int(linha["id_produto"]),
                linha["nome"],
                linha["categoria"],
                float(linha["preco"]),
                int(linha["estoque"]),
            ),
        )
        
conexao.commit()
print("Banco 'vendas_online.db' criado e 200 produtos importados com sucesso!\n")

# PASSO 4: Função reutilizável para consultar o banco (com try...except...finally)
def obter_dados_do_banco(query):
    try:
        conn = sqlite3.connect("vendas_online.db")
        cur = conn.cursor()
        cur.execute(query)
        return cur.fetchall()
    except sqlite3.Error as erro:
        print(f"Erro ao consultar o banco: {erro}")
        return None
    finally:
        if "conn" in locals():
            cur.close()
            conn.close()

# Fechar a conexão inicial de carga
cursor.close()
conexao.close()

# PASSO 5: Consultas DQL (SELECT / WHERE) + Gabarito da Atividade SQL
print("--- Exemplo 1: 5 primeiros produtos (SELECT *) ---")
for item in obter_dados_do_banco("SELECT * FROM produtos LIMIT 5;"):
    print(item)

print("\n--- Atividade 1: Produtos com estoque menor que 20 ---")
est_baixo = obter_dados_do_banco("SELECT nome, estoque FROM produtos WHERE estoque < 20;")
print(f"Total encontrados: {len(est_baixo)} | Primeiros 5: {est_baixo[:5]}")

print("\n--- Atividade 2: Nome e categoria com preço entre R$ 100 e R$ 500 ---")
faixa_preco = obter_dados_do_banco(
    "SELECT nome, categoria, preco FROM produtos WHERE preco BETWEEN 100 AND 500;"
)
print(f"Total encontrados: {len(faixa_preco)} | Primeiros 5: {faixa_preco[:5]}")

print("\n--- Atividade 3: Contagem total de produtos na tabela ---")
total = obter_dados_do_banco("SELECT COUNT(*) FROM produtos;")
print(f"Total de produtos cadastrados: {total[0][0]}")
