'''
Ex 6) A empresa precisa registrar diferentes vendas realizadas durante o dia.
Desenvolva um programa que permita cadastrar três vendas, contendo as 
seguintes informações:

● Nome do produto.
● Quantidade vendida.
● Preço unitário.
Cada venda deverá ser representada por um dicionário e armazenada em uma 
lista.
Ao final, exiba todas as vendas cadastradas
'''

vendas = []

for i in range(3):
    venda = {}
    venda['nome_produto'] = input(f"Digite o nome do produto da venda {i+1}: ")
    venda['quantidade_vendida'] = int(input(f"Digite a quantidade vendida da venda {i+1}: "))
    venda['preco_unitario'] = float(input(f"Digite o preço unitário da venda {i+1}: "))
    
    vendas.append(venda)
    

print("\nVendas cadastradas:")

for i, venda in enumerate(vendas, start=1):
    print(f"\nVenda {i}:")
    for chave, valor in venda.items():
        print(f"  {chave}: {valor}")




