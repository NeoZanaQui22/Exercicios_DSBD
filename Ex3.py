'''
3) Escreva um programa que leia valores médios de preços de um modelo 
de carro por 3 anos consecutivos e exiba o valor mais alto e mais baixo 
entre esses três anos

'''

ano1 = float(input('Informe o preço médio do carro no primeiro ano: '))
ano2 = float(input('Informe o preço médio do carro no segundo ano: '))
ano3 = float(input('Informe o preço médio do carro no terceiro ano: '))

valor_medio= (ano1 + ano2 + ano3) / 3

maior_valor = max(ano1, ano2, ano3)
menor_valor = min(ano1, ano2, ano3)

print(f'\nO valor médio do carro nos três anos foi de R${valor_medio:.2f}.')
print(f'O maior valor médio do carro foi de R${maior_valor:.2f}.')
print(f'O menor valor médio do carro foi de R${menor_valor:.2f}.')
