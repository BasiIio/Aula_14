import pandas as pd
import numpy as np
import os

os.system('cls')

df_planilha_custos = pd.read_csv('planilha_de_custos.csv')
print(df_planilha_custos.head())

print('\nDados Obtidos')
print(100 * '-')
print(df_planilha_custos.head())

# Criando nova coluna
# Valor + valor * porcentagem
df_planilha_custos['Custo Total (R$)'] = (
    df_planilha_custos['Preco de Compra (R$)'] +
    (df_planilha_custos['Preco de Compra (R$)'] * df_planilha_custos['Imposto (%)']/ 100) +
    df_planilha_custos['Frete (R$)'] +
    df_planilha_custos['Taxa Operacional (R$)']
)

print(df_planilha_custos.head())
print()
print(df_planilha_custos[['Produto', 'Custo Total (R$)']].head(10))

#-------------------------------------------------------------
# Uso da biblioteca numpy
array_custo_total = np.array(df_planilha_custos['Custo Total (R$)'])
#print(array_custo_total)

media = np.mean(array_custo_total)
print(f'\nMediana dos Custos: {media:.2f}')

median = np.median(array_custo_total)
print(f"Mediana do custo dos produtos é: {median:.2f}")

q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print('\nMedia das posições')
print(30*'=')
print(f'q1 = [{q1:.2f}]')
print(f'q2 = [{q2:.2f}]')
print(f'q3 = [{q3:.2f}]')
