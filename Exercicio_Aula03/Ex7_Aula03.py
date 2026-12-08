'''
Ex 7) Utilizando a lista de dicionários desenvolvida na atividade anterior, 
calcule e exiba:

● O valor total de cada venda, multiplicando a quantidade pelo preço 
unitário.
● O faturamento total da empresa.
● A quantidade total de produtos vendidos
'''

vendas = []

for i in range(3):
    venda = {}
    venda['nome_produto'] = input(f"Digite o nome do produto da venda {i+1}: ")
    venda['quantidade_vendida'] = int(input(f"Digite a quantidade vendida da venda {i+1}: "))
    venda['preco_unitario'] = float(input(f"Digite o preço unitário da venda {i+1}: "))
    
    vendas.append(venda)

faturamento_total = 0
quantidade_total_produtos = 0

print("\nVendas cadastradas e valores totais:")

for i, venda in enumerate(vendas, start=1):
    valor_total_venda = venda['quantidade_vendida'] * venda['preco_unitario']
    faturamento_total += valor_total_venda
    quantidade_total_produtos += venda['quantidade_vendida']
    
    print(f"\nVenda {i}:")
    print(f"  Nome do produto: {venda['nome_produto']}")
    print(f"  Quantidade vendida: {venda['quantidade_vendida']}")
    print(f"  Preço unitário: R$ {venda['preco_unitario']:.2f}")
    print(f"  Valor total da venda: R$ {valor_total_venda:.2f}")
