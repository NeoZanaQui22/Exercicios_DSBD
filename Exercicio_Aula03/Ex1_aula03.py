'''
Ex 1) A empresa precisa armazenar os valores das vendas 
realizadas durante o dia.

Desenvolva um programa em Python que permita:

● Solicitar ao usuário o valor de cinco vendas.
● Armazenar os valores em uma lista.
● Exibir todas as vendas cadastradas.
● Exibir a quantidade de vendas realizadas.
'''

vendas = []

for i in range(5):
    valor = float(input(f"Digite o valor da venda {i + 1}: "))
    vendas.append(valor)

print("\nVendas cadastradas")

if len(vendas) > 0:
    for i, valor in enumerate(vendas):
        print(f"Venda {i + 1}: R$ {valor:.2f} - Venda cadastrada com sucesso.")
else:
    print("Nenhuma venda cadastrada.")

print(f"\nQuantidade de vendas realizadas: {len(vendas)}")
