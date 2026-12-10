'''
Exercício 3 – Produtividade por máquina

Agrupe os dados por máquina CNC e calcule a quantidade total de 
peças produzidas por cada equipamento.
Construa um gráfico de barras utilizando Plotly.
O gráfico deverá apresentar título, valores nas barras e uma cor 
diferente para cada máquina.

Questão para análise: qual máquina apresentou a maior produção 
total?
Conceitos: groupby(), sum() e px.bar().

'''

import pandas as pd
import plotly.express as px

df = pd.read_csv('usinagem.csv')

# Agrupamento dos dados por máquina e cálculo da quantidade total de peças produzidas
produtividade_por_maquina = df.groupby('Maquina')['Quantidade'].sum().reset_index()

# Criação do gráfico de barras
fig = px.bar(
    
            produtividade_por_maquina, x='Maquina', y='Quantidade', 
             title='Produtividade por Máquina CNC',
             labels={'Quantidade': 'Quantidade Total de Peças Produzidas'},
             color='Maquina')

# Exibição do gráfico
fig.show



