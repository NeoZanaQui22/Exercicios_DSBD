'''
Ex 9) A empresa deseja identificar qual registro de venda apresentou o 
maior valor financeiro.
Desenvolva uma função denominada identificar_maior_venda(vendas) que 
receba a lista de vendas e retorne:

● O nome do produto associado à maior venda.
● O valor total dessa venda.

'''

def identificar_maior_venda(vendas):

    if not vendas:
        return None, 0.0

    maior_venda = vendas[0]
    valor_maior_venda = maior_venda['quantidade_vendida'] * maior_venda['preco_unitario']

    for venda in vendas[1:]:
        valor_total_venda = venda['quantidade_vendida'] * venda['preco_unitario']
        if valor_total_venda > valor_maior_venda:
            maior_venda = venda
            valor_maior_venda = valor_total_venda

    return maior_venda['nome_produto'], valor_maior_venda
