valor = int(input("digite o valor que deseja sacar( minimo R$10 e maximo R$600)"))
if valor >= 10 and valor <= 600:
    notas_100 = valor // 100
    valor = valor % 100
    notas_50 = valor // 50
    valor = valor % 50
    notas_10 = valor// 10
    valor = valor % 10
    notas_5 = valor // 5
    valor = valor % 5
    notas_1 = valor

    print("notas fornecidas:")
    if notas_100 > 0: print(f"{notas_100} nota(s) de R$ 100")
    if notas_50 > 0: print(f"{notas_50} nota(s) de R$ 50")
    if notas_10 > 0: print(f"{notas_10} nota(s) de R$ 10")
    if notas_5 > 0: print(f"{notas_5} nota(s) de R$ 5")
    if notas_1 > 0: print(f"{notas_1} nota(s) de R$ 1")
print("Valor inválido! O saque deve ser no mínimo R$ 10 e no máximo R$ 600.")

#Fernando Rossoni Fernandes