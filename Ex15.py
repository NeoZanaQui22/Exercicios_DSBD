'''
15)Solicite a temperatura e a umidade de um ambiente industrial. Exiba um alerta 
quando a temperatura ultrapassar 35 °C e a umidade estiver abaixo de 30%.

'''

temp = float(input('Digite a temperatura atual: '))
umidade = float(input('Digite a umidade atual: '))

if temp > 35:
    print('ATENÇÃO! Temperatura muito alta.')

elif umidade < 30:
    print('ATENÇÃO! Umidade do ar muito baixa:')

else:
    print('Ambiente com os padrões dentro da normalidade.')