'''
5) Um estabelecimento está vendendo combustíveis com descontos variados. Para o etanol, se a
quantidade comprada for maior ou igual 15 litros, o desconto será de 4% por litro. Caso contrário, será
de 3% por litro. Para o diesel, se a quantidade comprada for maior ou igual a 15 litros, o desconto
será de 5% por litro. Caso contrário, será de 3% por litro. O preço do litro de diesel é R$ 2,00, o preço
do litro de etanol é R$ 1,70, o preço da gasolina é R$ 4,50. Para gasolina maior ou igual a 20 L 3 %
de desconto. Se não, sem desconto. Escreva um programa que leia a quantidade de litros vendidos e
o tipo de combustível (E para etanol, D para diesel, G - Gasolina) e calcule o valor a ser pago pelo
cliente. Tenha em mente algumas dicas:

● O do valor do desconto será a multiplicação entre preço do litro, quantidade de litros e o valor
do desconto.
● O valor a ser pago por um cliente será o resultado da multiplicação do preço do litro pela
quantidade de litros menos o valor de desconto resultante do cálculo.

'''

litros_G = float(input('Informe a quantidade de litros de gasolina: '))
litros_E = float(input('Informe a quantidade de litros de etanol: '))
litros_D = float(input('Informe a quantidade de litros de diesel: '))

E = 1.70
D = 2.00
G = 4.50

if litros_E >= 15:
    desconto_E = E * litros_E * 0.04
else:
    desconto_E = E * litros_E * 0.03

if litros_D >= 15:
    desconto_D = D * litros_D * 0.05
else:
    desconto_D = D * litros_D * 0.03

if litros_G >= 20:
    desconto_G = G * litros_G * 0.03
else:
    desconto_G = 0

valor_a_pagar_E = (E * litros_E) - desconto_E
valor_a_pagar_D = (D * litros_D) - desconto_D   
valor_a_pagar_G = (G * litros_G) - desconto_G

print(f'O valor a ser pago pelo etanol é de R${valor_a_pagar_E:.2f}.')
print(f'O valor a ser pago pelo diesel é de R${valor_a_pagar_D:.2f}.')
print(f'O valor a ser pago pela gasolina é de R${valor_a_pagar_G:.2f}.')


