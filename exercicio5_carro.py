custo_fabrica = float(input("Digite o custo de fábrica do carro: "))

percentagem_distribuidor = 0.28
impostos = 0.45

custo_consumidor = custo_fabrica * (1 + percentagem_distribuidor + impostos)

print(f"O custo ao consumidor é: R$ {custo_consumidor:.2f}")

#Fernando Rossoni Fernandes
