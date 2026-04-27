minutos = int(input("Digite a quantidade de minutos: "))

valor_pago = 50.00

if minutos > 100:
    minutos_excedentes = minutos - 100
    valor_pago += minutos_excedentes * 2.00

print(f"Valor a pagar: R$ {valor_pago:.2f}")

#Fernando Rossoni Fernandes
