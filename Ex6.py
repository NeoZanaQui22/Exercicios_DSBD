'''
6) Em uma empresa de venda de imóveis você precisa criar um código que analise os
dados de vendas anuais para ajudar a diretoria na tomada de decisão. O código precisa
coletar os dados de quantidade de venda durante os anos de 2022 e 2023 e fazer um
cálculo de variação percentual. A partir do valor da variação, deve ser enviada às
seguintes sugestões:

● Para variação acima de 20%: bonificação para o time de vendas.
● Para variação entre 2% e 20%: pequena bonificação para time de vendas.
● Para variação entre 2% e -10%: planejamento de políticas de incentivo às vendas.
● Para bonificações abaixo de -10%: corte de gastos.

'''

vendas_2022 = float(input("Digite as vendas de 2022: "))
vendas_2023 = float(input("Digite as vendas de 2023: "))

var_vendas = ((vendas_2023 - vendas_2022) / vendas_2022) * 100
print(f"{var_vendas:.2f}%")

if var_vendas > 20:
  print("Bonificação ao time de vendas")

elif 2 <= var_vendas <= 20:
  print("Pequena bonificação")

elif -10 <= var_vendas < 2:
  print("Incentivo de vendas")

else:
  print("Corte de gasto")  # type: ignore