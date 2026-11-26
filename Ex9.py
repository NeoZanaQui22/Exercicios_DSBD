'''
9) Uma empresa deseja identificar o nível de consumo energético de 
suas máquinas.
Solicite o nome da máquina, sua potência em kW e a quantidade de horas 
de funcionamento.Calcule o consumo:

Classifique o resultado conforme faixas didáticas:
● Menos de 100 kWh: Baixo consumo.
● De 100 até menos de 300 kWh: Consumo moderado.
● 300 kWh ou mais: Alto consumo
'''

nome_maquina = input("Digite o nome da máquina: ")
potencia_maquina = float(input("Digite a potência da máquina em kW: "))
horas_funcionamento = float(
    input("Digite a quantidade de horas trabalhadas: ")
)

consumo_kwh = potencia_maquina * horas_funcionamento

print(f"\nConsumo total da máquina {nome_maquina}: {consumo_kwh:.2f} KWh")

if consumo_kwh < 100:
  print("Classificação: Baixo consumo!")

elif 100 <= consumo_kwh < 300:
  print("Classificação: Consumo moderado!")

else:
  print("Classificação: Alto consumo!")
