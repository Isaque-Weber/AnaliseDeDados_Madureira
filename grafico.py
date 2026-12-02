import pandas as pd
import matplotlib.pyplot as plt
from resolucao import df_transacoes

# 1. Contar a frequência de cada tipo de operação (compra: 14, venda: 8):
contagem_operacao = df_transacoes['operacao'].value_counts()

# 2. Criar e exibir o gráfico de barras:
contagem_operacao.plot(kind='bar', title='Tipos de Operação')
plt.show()
