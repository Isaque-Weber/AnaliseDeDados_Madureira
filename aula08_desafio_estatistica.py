import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt

# 1. Conecta o banco de dados
conexao = sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()

# 2. Converte a coluna 'preco' para Array NumPy
valores_array = df_pedidos['valor_total'].to_numpy()

print(type(valores_array), '-> Total:', len(valores_array))

# Calculando a distância nos preços da loja
media = np.mean(valores_array)
mediana = np.median(valores_array)
distancia = (media - mediana) / mediana

print(f'Média: R${media:.2f}')
print(f'Mediana: R${mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}%')

# Como interpretar essa distância?!?!?!
if abs(distancia) <= 0.10:      #Até 10%
    print('A média é confiável!')
elif abs(distancia) < 0.25:     # Entre 10% e 25%
    print('Influência moderada de valores extremos')
else:                           # 25% ou mais
    print('Média não confiável! Use a mediana como referência.')

# Plotagem do gráfico: Histograma
plt.hist(valores_array, bins=30, color='#008080', edgecolor='white', log=True)
#Teste mudar o valor de bins para 10 ou 30 para ver a diferença
plt.title('Distribuição dos Preços dos Pedidos')
plt.xlabel('Preço(R$)')
plt.ylabel('Quantidade dos Pedidos')
plt.show()


# # Início do segundo gráfico
# plt.figure(figsize=(10, 4))

# # vert=False deixa o boxplot na horizontal (mais fácil de ler valores em R$)
# plt.boxplot(valores_array, vert=False, patch_artist=True,
#             boxprops=dict(facecolor='#008080', color='#004d4d'),
#             medianprops=dict(color='yellow', linewidth=2))

# # Adiciona uma linha vertical tracejada para mostrar onde a Média foi "puxada"
# plt.axvline(media, color='red', linestyle='--', linewidth=2, label=f'Média: R$ {media:.2f}')
# plt.axvline(mediana, color='gold', linestyle=':', linewidth=2, label=f'Mediana: R$ {mediana:.2f}')

# plt.title('Análise de Dispersão e Outliers nos Valores dos Pedidos')
# plt.xlabel('Valor Total do Pedido (R$)')
# plt.yticks([]) # Remove o número "1" do eixo Y
# plt.legend()
# plt.grid(axis='x', linestyle='--', alpha=0.5)
# plt.show()
