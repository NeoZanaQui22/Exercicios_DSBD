'''
10) Uma empresa deseja analisar o desempenho mensal de seus 
vendedores.Desenvolva um programa que solicite o nome de um 
vendedor, sua meta mensal e o valor total vendido.
 O programa deverá calcular o percentual de atingimento da meta e 
classificar o desempenho:

Percentual da meta                                  Situação

Abaixo de 80%                                       Abaixo da meta
80% até menos de 100%                               Próximo da meta
100% até menos de 120%                              Meta atingida
120% ou mais                                        Meta superada

Valide se a meta é maior que zero e se as vendas não são negativas. 

'''

vendedor = input('Digite seu nome: ')
meta_vendas = float(input('Digite a meta mensal: '))
valor_vendas = float(input('Digite o valor total de vendas: '))

if meta_vendas > 0 and valor_vendas >= 0:
  
  percentual_meta = (valor_vendas / meta_vendas) * 100
  print(f'\nVendedor: {vendedor}')
  print(f'Atingimento da meta: {percentual_meta:.2f}%')

  
  if percentual_meta < 80:
    print('Abaixo da meta')
  elif 80 <= percentual_meta < 100:
    print('Próximo da meta')
  elif 100 <= percentual_meta <= 120:
    print('Meta Atingida')
  else:
    print('Meta Superada')

else:
  print('Erro!! A meta mensal deve ser maior que zero e as vendas não podem ser "NEGATIVAS"')


