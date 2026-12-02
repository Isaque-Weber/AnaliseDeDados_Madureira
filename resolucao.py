import pandas as pd

# DataFrames: Lendo Planilhas do Excel
df = pd.read_excel('base_invest.xlsx')  # Lê a planilha Excel da Pasta

# print(df.head())                       # Exibe as 5 primeiras linhas

# Abrir abas de planilhas do excel diferentes
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

# print(df_transacoes.head())
# print(df_ativo.head())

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

# print("Resposta da pergunta 1:")
# print(max_compra_preco)
# print(min_compra_preco)
# print(max_venda_preco)
# print(min_venda_preco)

# 3. Pergunta 2: Total por Ativo
# Calcular o valor total de cada transação (Quantidade * Preço)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

# Agrupar por 'id_ativo' e somar o 'valor_total' utilizando o (.groupby())
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

# Encontrar o 'id_ativo" com o maior valor total utilizando (.idxmax())
id_ativo_maior_valor = valor_por_ativo.idxmax()
# print("Resposta da primeira parte da pergunta 2:")
# print(id_ativo_maior_valor)


# 3.2 Pergunta 2 (agora buscando pelo CNPJ)
# Filtrar df_ativo pelo id campeão
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]

# print("Resposta parcial da pergunta 2: CNPJ")
# print(cnpj_maior_valor)

# Use .groupby() em 'id_participante' e depois .sum() na coluna 'valor_total':
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
# print("Resposta do valor por participante:")
# print(valor_por_participante)