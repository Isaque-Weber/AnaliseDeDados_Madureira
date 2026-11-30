import pandas as pd

idades_lista = [25, 30, 22, 28]

idades_series = pd.Series([25, 30, 22, 28])

# print(f"Lista: \n{idades_lista}\n")
# print(f"Series: \n{idades_series}")

# Manipulando Series e Consultas
notas = pd.Series([9.5, 8.0, 7.5, 9.0], index=['João', 'Maria', 'Pedro', 'Ana'])

# print(notas['Maria'])       # Acessando a nota da Maria pelo rótulo
# print(notas.iloc[2])        # Acessando a nota de Pedro pela posição
# print(notas.mean())         # Calculando a média das notas
# print(notas[notas > 8])     # Filtrando notas maiores que 8
# print(notas.describe())     # Estatísticas descritivas das notas

# Operações aritméticas e Entre Duas Series

# Aumentar todas as notas em 10% de uma vez só
notas_ajustadas = notas * 1.10
print(notas_ajustadas)

# Comparar com uma segunda series
notas_exame_final = pd.Series([10.0, 7.5, 8.0, 9.5], index=['João', 'Maria', 'Pedro', 'Ana'])
diferenca = notas_exame_final - notas_ajustadas

print(diferenca)

# DataFrames: Lendo Planilhas do Excel

df = pd.read_excel('base_invest.xlsx')  # Lê a planilha Excel da Pasta

print(df.head())                       # Exibe as 5 primeiras linhas

# Abrir abas de planilhas do excel diferentes
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

print(df_transacoes.head())
print(df_ativo.head())

# Perguntas da análise: 
# Quais são as máximas e mínimas de operação de compra e venda das transações:
# Qual CNPJ temo o tivo de maior valor?
# Qual o valor total de transações de cada participante?

# Pergunta 1 (Máximo e Mínimo)

# 1. Filtrar o DataFrame pela coluna ' operacao'
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

# 2. Encontrar o preço máximo e mínimo em cada operação:
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()