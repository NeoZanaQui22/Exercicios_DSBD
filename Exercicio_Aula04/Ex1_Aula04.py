'''
Exercício 1 – Importação e exploração dos dados
Desenvolva um programa em Python capaz de:

- Importar o arquivo usinagem utilizando Pandas.
- Exibir os dez primeiros registros.
- Exibir a quantidade de linhas e colunas.
- Identificar os tipos de dados.
- Verificar a existência de valores nulos.
- Apresentar um resumo estatístico.

Conceitos: read_csv(), head(), shape, info(), isnull() e 
describe()

'''

import pandas as pd

df = pd.read_csv('usinagem.csv')

print("Dez primeiros registros:")
print(df.head(10))

print("Quantidade de linhas e colunas:")
print(df.shape)

print("Tipos de dados:")
print(df.dtypes)

print("Valores nulos:")
print(df.isnull().sum())

print("Resumo estatístico:")
print(df.describe())

