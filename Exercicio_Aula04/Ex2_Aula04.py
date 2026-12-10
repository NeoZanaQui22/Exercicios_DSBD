'''
Exercício 2 – Indicadores de produção da base de dados 
usinagem

Calcule e apresente os seguintes indicadores industriais:

- Temperatura média de operação.
- Velocidade média de rotação.
- Tempo médio de ciclo.
- Temperatura máxima registrada.
- Quantidade total de peças produzidas.
- Quantidade total de peças defeituosas.
- Quantidade total de peças aprovadas.
- Percentual geral de peças defeituosas.

Para calcular a taxa de defeitos por máquina

Taxa de defeitos por máquina = (Quantidade de peças defeituosas / Quantidade total de peças produzidas) * 100
'''

import pandas as pd

df = pd.read_csv('usinagem.csv')

# Cálculo dos indicadores
temperatura_media = df['Temperatura'].mean()    
velocidade_media = df['Velocidade'].mean()
tempo_medio_ciclo = df['Tempo_Ciclo'].mean()
temperatura_maxima = df['Temperatura'].max()
quantidade_total_pecas = df['Quantidade'].sum()
quantidade_total_defeituosas = df['Defeituosas'].sum()

quantidade_total_aprovadas = quantidade_total_pecas - quantidade_total_defeituosas

percentual_defeituosas = (quantidade_total_defeituosas / quantidade_total_pecas) * 100

# Cálculo da taxa de defeitos por máquina
taxa_defeitos_por_maquina = (df['Defeituosas'] / df['Quantidade']) * 100

# Exibição dos resultados
print("Indicadores de produção:")       
print(f"Temperatura média de operação: {temperatura_media:.2f}")
print(f"Velocidade média de rotação: {velocidade_media:.2f}")
print(f"Tempo médio de ciclo: {tempo_medio_ciclo:.2f}")
print(f"Temperatura máxima registrada: {temperatura_maxima:.2f}")
print(f"Quantidade total de peças produzidas: {quantidade_total_pecas}")
print(f"Quantidade total de peças defeituosas: {quantidade_total_defeituosas}")
print(f"Quantidade total de peças aprovadas: {quantidade_total_aprovadas}")
print(f"Percentual geral de peças defeituosas: {percentual_defeituosas:.2f}%")
print("\nTaxa de defeitos por máquina:")



