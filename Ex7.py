'''
7) Desenvolva um programa que solicite dois números e uma operação 
matemática (+, -, * ou /). Utilize estruturas condicionais para identificar 
a operação e apresentar o resultado. Caso o usuário escolha uma 
divisão por zero, exiba uma mensagem de erro.

'''

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))

adicao = n1 + n2
subtracao = n1 - n2
multiplicacao = n1 * n2
divisao = n1 * n2

print(adicao)
print(subtracao)
print(multiplicacao)
print(divisao)

if divisao == 0:
    print('Erro!! Divisão por zero.')

else:
    print('Divisão correta')