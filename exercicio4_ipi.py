ipi = float(input("Digite a porcentagem do IPI: "))

cod1 = input("Código da peça 1: ")
valor1 = float(input("Valor unitário da peça 1: "))
quant1 = int(input("Quantidade de peças 1: "))

cod2 = input("Código da peça 2: ")
valor2 = float(input("Valor unitário da peça 2: "))
quant2 = int(input("Quantidade de peças 2: "))

valor_total = (valor1 * quant1 + valor2 * quant2) * (ipi / 100 + 1)

print(f"\nValor total a ser pago: R$ {valor_total:.2f}")

#Fernando Rossoni Fernandes
