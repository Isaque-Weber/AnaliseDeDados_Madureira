import csv, pandas as pd, numpy as np, matplotlib.pyplot as plt

# df = pd.read_csv('treinamento_alunos.csv')
# print(df.head(10))

linhas = []

with open('vendas_sujas_aula09.csv', 'r', encoding='utf-8') as f:
    for partes in csv.reader(f):
        # if len(partes) == 6:    # Corrige Lucas Ferrão
        #     partes = partes[:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df = pd.DataFrame(linhas[1:], columns=linhas[0])

# Nomeia colunas (curtos e sem acentos)
# ID_PEDIDO,CLIENTE,DATA_COMPRA,VALOR_PAGO,CATEGORIA
df.columns = ['id_pedido', 'cliente', 'data_compra', 'valor_pago', 'categoria']

# Remove espaços com o método (.strip) e corrige escapes '\xcr\xa3' -> 'ã'
def corrigir_texto(texto):
    texto = str(texto).strip()
    # if '\\x' in texto:
    #     texto = texto.encode('latin-1').decode('unicode_escape')
    #     texto = texto.encode('latin-1').decode('utf-8')
    return texto

df['cliente'] = df['cliente'].apply(corrigir_texto)
df['categoria'] = df['categoria'].apply(corrigir_texto)

# Início do tratamento dos valores
def limpar_valor(valor):
    texto = str(valor).replace('R$', '').strip()
    if ',' in texto:
        texto = texto.replace('.', '').replace(',', '.')
    return texto

# errors='coerce' transforma qualquer texto inválido em NaN
df['valor_pago'] = pd.to_numeric(
    df['valor_pago'].apply(limpar_valor), errors='coerce'
)
df['id_pedido'] = pd.to_numeric(df['id_pedido'], errors='coerce')

# início do tratamento das datas e dos nulos
df['data_compra'] = pd.to_datetime(df['data_compra'], dayfirst=True, format='mixed', errors='coerce')
print('Datas inváldias vazias:', df['data_compra'].isna().sum())

df['data_fmt'] = df['data_compra'].dt.strftime('%d/%m/%Y')
df['data_fmt'] = df['data_fmt'].fillna('DATA INVÁLIDA')

# Média, mediana e distância
media_antes = np.mean(df['valor_pago'])
mediana_antes = np.median(df['valor_pago'])
dist_antes = (media_antes - mediana_antes)/ mediana_antes

print(f'ANTES -> Média: R$ {media_antes:,.2f} | Mediana: R$ {mediana_antes:,.2f}')
print(f'Distância: {dist_antes * 100:.2f}%')

# ID_PEDIDO,CLIENTE,DATA_COMPRA,VALOR_PAGO,CATEGORIA
df = df.drop_duplicates(
    subset=['cliente', 'data_compra', 'valor_pago', 'categoria'])
df_limpo = df[df['valor_pago'] < 5000].copy()

media_dps = np.mean(df_limpo['valor_pago'])
mediana_dps = np.median(df_limpo['valor_pago'])
distancia_dps = (media_dps - mediana_dps)/ mediana_dps

print(f'DEPOIS -> Média: R$ {media_dps:,.2f} | Mediana: R$ {mediana_dps:,.2f}')
print(f'Distância: {distancia_dps * 100:.2f}%')

# 1. Salvar CSV limpo (utf-8-sig abre perfeito no Excel!)
df_limpo[['id_pedido', 'cliente', 'data_fmt', 'valor_pago', 'categoria']].to_csv(
    'vendas_limpas.csv', index=False, encoding='utf-8-sig')
# 2. Novo gráfico: barras horizontais (ótimo quando há nomes!)
df_ord = df_limpo.sort_values(by='valor_pago')
plt.barh(df_ord['cliente'], df_ord['valor_pago'], color='#008080')
plt.axvline(media_dps, color='#292255', linestyle='--', label=f'Média: R$ {media_dps:.2f}')
plt.title('valor_pago após Limpeza') ; plt.xlabel('valor_pago (R$)')
plt.legend() ; plt.tight_layout() ; plt.show()
