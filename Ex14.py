'''
14) Solicite o valor de uma compra e informe se o cliente é VIP. O cliente receberá 10% 
de desconto quando a compra for superior a R$ 500 ou ele for VIP. 
'''

valor = float(input('Digite o valor da compra: '))

if valor > 1000:
    print("Parabéns você é nosso cliente VIP!")

elif valor > 500:
    print("Você ganhou 10% de desconto!")

else:
    print('Parabéns pela compra!')