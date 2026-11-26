''' 
1) Escreva um programa que peça à pessoa usuária para fornecer dois 
números e exibir o número maior

 '''

n1 = input('Escreva o primeiro número: ')
n2 = input('Escreva o segundo número: ')

if n1 > n2:
    print(f'O número {n1} é maior que o número {n2}.')
elif n2 > n1:
    print(f'O número {n2} é maior que o número {n1}.')
else:
    print(f'Os números {n1} e {n2} são iguais.')