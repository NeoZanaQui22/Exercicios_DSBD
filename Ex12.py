'''
12) Um sistema monitora a temperatura e a vibração de uma máquina industrial.
Criar um programa para permitir que o usuário digite a temperatura e o sistema emita 
um alerta quando a temperatura ultrapassar 80 °C ou a vibração ultrapassar 15 mm/s.

'''

temp = float(input('Digite a temperatura atual: '))
vibracao = float(input('Digite a vibração atual: '))

if temp > 80 or vibracao > 15:
    print('ALERTA!! Equipamento com extrema Temperatura ou Vibração. ')

else:
    print('Equipamento dentro dos padrões.')