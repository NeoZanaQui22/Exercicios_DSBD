'''
8) Uma loja oferece descontos de acordo com o valor total da compra. 
Solicite o nome do cliente e o valor da compra. 

Valor da Compra:                                Desconto

Abaixo de R$100                                    0%
De R$100 até menos de R$500                        5%
De R$500 até menos de R$1000                       10%
De R$1000 ou mais                                  15%

'''

nome = input("Digite seu nome: ")
compra = float(input("Digite o valor da compra: "))

if compra < 100:
  print(f"{nome}, você tem 0% de desconto.")

elif 100 <= compra < 500:
  print(f"{nome}, você obteve 5% de desconto.")

elif 500 <= compra <= 1000:
  print(f"{nome}, você obteve 10% de desconto.")

else:
  print(f"{nome}, você obteve 15% de desconto.")
