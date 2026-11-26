'''
4) Escreva um programa que pergunte o preço de três produtos e indique 
qual o produto com menor preço

'''

produto1 = float(input('Informe o preço do primeiro produto: '))
produto2 = float(input('Informe o preço do segundo produto: '))
produto3 = float(input('Informe o preço do terceiro produto: '))

menor_preco = min(produto1, produto2, produto3)

print(f'O produto com menor preço é o de R${menor_preco:.2f}.')