'''
Ex 8) Para melhorar a organização e permitir a reutilização do código, 
implemente as seguintes funções:

● calcular_faturamento(vendas): retorna o faturamento total.
● calcular_quantidade(vendas): retorna a quantidade total de 
produtos vendidos.
● calcular_ticket_medio(vendas): retorna o valor médio por 
registro de venda.

As funções deverão receber a lista de vendas como parâmetro e retornar os 
resultados utilizando o comando return.

'''

def calcular_faturamento(vendas):
    
    faturamento_total = 0
    for venda in vendas:
        valor_total_venda = venda['quantidade_vendida'] * venda['preco_unitario']
        faturamento_total += valor_total_venda
    return faturamento_total

def calcular_quantidade(vendas):
    quantidade_total = 0
    for venda in vendas:
        quantidade_total += venda['quantidade_vendida']
    return quantidade_total

def calcular_ticket_medio(vendas):
    faturamento_total = calcular_faturamento(vendas)
    quantidade_total = calcular_quantidade(vendas)
    if quantidade_total == 0:
        return 0
    return faturamento_total / quantidade_total 

