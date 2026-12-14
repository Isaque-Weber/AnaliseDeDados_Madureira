# ==============================================================================
# AULA 10 (UC 2) — PARTE 1 (GUIADA EM SALA): OUTLIERS (IQR) E PAINEL BOXPLOT
# ==============================================================================
# Este arquivo acompanha EXATAMENTE as células dos Slides 11 a 16
# (espelho exato de aula10_outliers_boxplot.ipynb).
# Execute na pasta onde está o arquivo vendas_produtos.csv.

# --- CÉLULA 1 (SLIDE 11): Carregar base, Quartis e Amplitude Total ---
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df_produtos = pd.read_csv('vendas_produtos.csv')
precos = df_produtos['preco'].to_numpy()

media = np.mean(precos)
mediana = np.median(precos)
minimo = np.min(precos)
maximo = np.max(precos)
amplitude = maximo - minimo
q1 = np.percentile(precos, 25)
q3 = np.percentile(precos, 75)

print(f'Mínimo: R$ {minimo:.2f} | Máximo: R$ {maximo:.2f} | Amplitude: R$ {amplitude:.2f}')
print(f'Q1: R$ {q1:.2f} | Mediana (Q2): R$ {mediana:.2f} | Q3: R$ {q3:.2f}')

# --- CÉLULA 2 (SLIDE 12): Calcular IQR, Limites (LI e LS) e checar Média ---
iqr = q3 - q1
limite_inferior = q1 - (1.5 * iqr)
limite_superior = q3 + (1.5 * iqr)

print(f'IQR: R$ {iqr:.2f}')
print(f'Limite Inferior (LI): R$ {limite_inferior:.2f}')
print(f'Limite Superior (LS): R$ {limite_superior:.2f}')

if q1 <= media <= q3:
    print(f'Média (R$ {media:.2f}) está DENTRO da faixa [Q1, Q3].')
else:
    print(f'Média (R$ {media:.2f}) está FORA da faixa [Q1, Q3].')

# --- CÉLULA 3 (SLIDE 13): Filtrar Outliers Superiores e Inferiores ---
outliers_sup = df_produtos[df_produtos['preco'] > limite_superior]
outliers_sup = outliers_sup.sort_values(by='preco', ascending=False)

outliers_inf = df_produtos[df_produtos['preco'] < limite_inferior]
outliers_inf = outliers_inf.sort_values(by='preco', ascending=True)

print(f'Outliers Superiores: {len(outliers_sup)} produtos')
print(outliers_sup[['nome', 'preco']].head())
print(f'Outliers Inferiores: {len(outliers_inf)} produtos')

# --- CÉLULA 4 (SLIDES 15 e 16 — na MESMA célula no Jupyter!): Painel 1 x 2 ---
# Separando normais e outliers para colorir diferente
normais = df_produtos[df_produtos['preco'] <= limite_superior]

fig, axes = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={'width_ratios': [1.3, 1]})

# Gerando um espalhamento horizontal aleatório (jitter) para as bolinhas não sobreporem
np.random.seed(42)
jitter_normais = np.random.normal(0, 0.08, size=len(normais))
jitter_outliers = np.random.normal(0, 0.08, size=len(outliers_sup))

# Plotando as bolinhas
axes[0].scatter(jitter_normais, normais['preco'], color='#008080', alpha=0.6, s=50, label='Preços Normais')
axes[0].scatter(jitter_outliers, outliers_sup['preco'], color='#D9534F', alpha=0.85, s=65, edgecolor='black', label='Outliers Superiores')

# Linhas de referência (Mediana e Limite Superior)
axes[0].axhline(limite_superior, color='#D9534F', linestyle='--', linewidth=1.5, label=f'Limite Superior (R$ {limite_superior:,.2f})')
axes[0].axhline(mediana, color='#292255', linestyle=':', linewidth=1.5, label=f'Mediana (R$ {mediana:,.2f})')

# Limpando e ajustando o gráfico
axes[0].set_title('Dispersão de Preços e Detecção de Outliers', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Preço (R$)', fontsize=10)
axes[0].set_xlim(-0.4, 0.4)
axes[0].set_xticks([]) # Esconde os números do eixo X (que são só espalhamento visual)
axes[0].grid(axis='y', linestyle='--', alpha=0.4)
axes[0].legend(loc='upper right', frameon=True)

# Painel direito: Resumo estatístico
axes[1].axis('off')
axes[1].set_title('Resumo Estatístico de Produtos', fontsize=12, fontweight='bold', loc='left', x=0.05)

resumo = (
    f'Média: R$ {media:,.2f}\n'
    f'Mediana: R$ {mediana:,.2f}\n\n'
    f'Q1: R$ {q1:,.2f}  |  Q3: R$ {q3:,.2f}\n'
    f'IQR: R$ {iqr:,.2f}\n\n'
    f'Limite Inferior: R$ {limite_inferior:,.2f}\n'
    f'Limite Superior: R$ {limite_superior:,.2f}\n\n'
    f'Mín / Máx: R$ {minimo:,.2f} / R$ {maximo:,.2f}\n'
    f'Amplitude: R$ {amplitude:,.2f}\n'
    f'Outliers Superiores: {len(outliers_sup)} produtos'
)

axes[1].text(
    0.05, 0.90, resumo, transform=axes[1].transAxes, parse_math=False,
    fontsize=11, va='top', linespacing=1.4,
    bbox=dict(boxstyle='round,pad=0.8', facecolor='#EAF7F5', edgecolor='#008080', alpha=0.8)
)

plt.tight_layout()
plt.show()