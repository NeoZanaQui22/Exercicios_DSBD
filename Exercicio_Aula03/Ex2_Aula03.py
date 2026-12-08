'''
Ex 2) Utilizando a lista de vendas desenvolvida na atividade anterior, 
implemente um programa que apresente os seguintes indicadores:
● Valor total das vendas.
● Valor médio das vendas.
● Maior valor de venda.
● Menor valor de venda.
Exemplo de dados:
vendas = [150, 350, 280, 500, 720]
'''
# Lista da atividade anterior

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

# Calcular os indicadores
valor_total = sum(vendas)
valor_medio = valor_total / len(vendas) if len(vendas) > 0 else 0
maior_venda = max(vendas) if len(vendas) > 0 else 0
menor_venda = min(vendas) if len(vendas) > 0 else 0

# Apresentar os resultados
print(f"Valor total das vendas: R$ {valor_total:.2f}")
print(f"Valor médio das vendas: R$ {valor_medio:.2f}")
print(f"Maior valor de venda: R$ {maior_venda:.2f}")
print(f"Menor valor de venda: R$ {menor_venda:.2f}")