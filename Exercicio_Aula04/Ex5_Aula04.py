'''
Exercício 5 – Análise dos parâmetros de usinagem
Construa um gráfico de dispersão que permita analisar a relação 
entre a velocidade de rotação e a temperatura de operação das 
máquinas CNC.
Questão para análise: existe uma relação aparente 
entre o aumento da velocidade de rotação e a 
temperatura de operação?
Conceito: px.scatter()
'''

import pandas as pd
import plotly.express as px     

df = pd.read_csv('usinagem.csv')

# Criação do gráfico de dispersão
fig = px.scatter(
    df, x='Velocidade', y='Temperatura',
    title='Relação entre Velocidade de Rotação e Temperatura de Operação',
    labels={'Velocidade': 'Velocidade de Rotação (RPM)', 'Temperatura': 'Temperatura de Operação (°C)'},
    color='Maquina', hover_data=['Maquina']
)

# Exibição do gráfico
fig.show()

