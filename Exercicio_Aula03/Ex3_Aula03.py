'''
Ex 3) A empresa deseja identificar quais vendas atingiram a 
meta comercial estabelecida de R$ 500,00 por venda.
Utilizando uma lista e estruturas de repetição e condicionais, 
desenvolva um programa que permita:
● Exibir as vendas que atingiram a meta.
● Exibir as vendas que não atingiram a meta.
● Contabilizar quantas vendas atingiram a meta.
● Calcular o percentual de vendas que atingiram a meta.

'''

vendas = []

for i in range(5):
    valor = float(input(f"Digite o valor da venda {i+1}: "))
    vendas.append(valor)

meta = 500.0

atingiram_meta = []
nao_atingiram_meta = []

for venda in vendas:
    if venda >= meta:
        atingiram_meta.append(venda)
    else:
        nao_atingiram_meta.append(venda)

print("\nVendas que atingiram a meta:")
for venda in atingiram_meta:
    print(f"R$ {venda:.2f}")
    
print("\nVendas que não atingiram a meta:")
for venda in nao_atingiram_meta:
    print(f"R$ {venda:.2f}")

print(f"\nQuantidade de vendas que atingiram a meta: {len(atingiram_meta)}")
print(f"Percentual de vendas que atingiram a meta: {(len(atingiram_meta) / len(vendas)) * 100:.2f}%")       
