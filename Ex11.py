'''
11) Uma indústria utiliza sensores para monitorar a temperatura de suas 
máquinas. Desenvolva um programa que solicite o nome da máquina e sua 
temperatura atual em graus Celsius. Utilize estruturas condicionais para 
determinar o estado operacional:

Temperatura                             Estado

Abaixo de 40°C                          Operação normal
De 40°C até menos de 60°C               Atenção
De 60°C até 80°C                        Alerta de aquecimento
Acima de 80°C                           Temperatura crítica

Caso a temperatura seja Crítica, apresente a mensagem:
"ALERTA: Verificar imdiatamente a máquina!"

'''

n_maquina = input('Digite o nome da máquina: ')
temperatura_maquina = float(input('Digite a temperatura em graus Celsius (°C)'))

print(f'A {n_maquina} está com a temperatura atual em {temperatura_maquina:.2f}°C')

if temperatura_maquina < 40:
    print('Operacao normal')

elif 40 <= temperatura_maquina < 60:
    print('Atenção')

elif 60 <= temperatura_maquina <80:
    print('Alerta de aquecimento')

else:
    print('Temperatura critica')
    print("ALERTA: verificar imediatamente a máquina!")