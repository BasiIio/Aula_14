import pandas as pd
import numpy as np
import os

os.system('cls')

df_planilha_moveis = pd.read_csv('planilha_moveis.csv')
print(df_planilha_moveis.head(5))


df_planilha_moveis ['Valor total'] = (df_planilha_moveis['Vendidos']) * (df_planilha_moveis['Preco'])

array_planilha_moveis = np.array(df_planilha_moveis['Valor total'])

media = np.mean (array_planilha_moveis)

q1 = np.quantile (array_planilha_moveis, 0.25)
q2 = np.quantile (array_planilha_moveis, 0.50)
q3 = np.quantile (array_planilha_moveis, 0.75)

print('\nSegue abaixo informações requisitadas')
print(30 * '+')
print(f'Média: {media:.2}')
print(f"Faixa com os menores valores de venda {q1:.2f}")
print(f"Valor padrão central das vendas {q2:.2f}")
print(f"Maior representatividade financeira {q3:.2f}")




#faixa de menores valores dsa venda
#Qual valor representa o padrão central
#A partir de que faixa estão os produtos com maior valor financeiro 