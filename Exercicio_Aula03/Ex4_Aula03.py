'''
Ex 4) A empresa possui cinco categorias fixas de produtos:
● Sensores.
● Motores elétricos.
● Controladores industriais.
● Inversores de frequência.
● Equipamentos de automação

Desenvolva um programa que permita:
● Armazenar as categorias em uma tupla.
● Exibir todas as categorias disponíveis.
● Solicitar ao usuário o índice de uma categoria.
● Verificar se o índice informado é válido.
● Exibir a categoria selecionada
'''

categorias = (
    "Sensores",
    "Motores elétricos",
    "Controladores industriais",
    "Inversores de frequência",
    "Equipamentos de automação"
)

print("Categorias disponíveis:")
for i, categoria in enumerate(categorias):
    print(f"{i}: {categoria}")  


indice = int(input("Digite o índice da categoria desejada: "))

if 0 <= indice < len(categorias):
    print(f"Categoria selecionada: {categorias[indice]}")
else:
    print("Índice inválido.")

