# Programa de cálculo de consumo de energia elétrica
# Autor: Martinho

# Entrada
nome = input("Digite o nome do cliente: ")
aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência do aparelho em watts: "))
horas = float(input("Digite o número de horas que o aparelho é utilizado por dia: "))

# Processamento
consumomensal = (potencia * horas * 30) / 1000 # Convertendo para kWh
custo = consumomensal * 0.60 # Considerando o custo de R$ 0,60 por kWh

# Saída
print(f"Cliente: {nome}")
print(f"Aparelho: {aparelho}")
print(f"Consumo mensal: {consumomensal:.2f} kWh/mês")
print(f"Custo mensal: R$ {custo:.2f}")

if custo > 100:
    print("Aviso: Modere o consumo")
else:
    print("Consumo saudável")