'''
Ex 5) A empresa necessita armazenar informações mais detalhadas sobre 
seus produtos.
Desenvolva um programa que solicite ao usuário:

Código do produto.
Nome do produto.
Categoria.
Preço unitário.
Quantidade em estoque.
Armazene essas informações em um dicionário e, posteriormente, exiba os 
dados cadastrados.

'''

produto = {}

produto['codigo'] = input("Digite o código do produto: ")
produto['nome'] = input("Digite o nome do produto: ")   
produto['categoria'] = input("Digite a categoria do produto: ")
produto['preco_unitario'] = float(input("Digite o preço unitário do produto: "))
produto['quantidade_estoque'] = int(input("Digite a quantidade em estoque do produto: "))   

print("\nDados do produto cadastrado:")
for chave, valor in produto.items():
    print(f"{chave}: {valor}")

