''' 
2) Escreva um programa que solicite o percentual de crescimento de 
 produção de uma empresa e informe se houve um crescimento 
(porcentagem positiva) ou um decrescimento (porcentagem negativa)

'''


percentual = float(input('Informe o percentual de crescimento: '))

if percentual >0:
    print(f'Houve um crescimento de {percentual}%.')
elif percentual <0:
    print(f'Houve um decrescimento de {percentual}%.')
else:
    print('Não houve crescimento nem decrescimento.')