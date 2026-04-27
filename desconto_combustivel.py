litros = float(input("Digite o número de litros vendidos: "))
tipo = input("Digite o tipo de combustível (A para Álcool, G para Gasolina): ").upper()

preco_gasolina = 2.99
preco_alcool = 2.19

if tipo == 'A':
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
    valor_total = litros * preco_alcool * (1 - desconto)
    print(f"\nCombustível: Álcool")
    print(f"Valor a pagar: R$ {valor_total:.2f}")
elif tipo == 'G':
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
    valor_total = litros * preco_gasolina * (1 - desconto)
    print(f"\nCombustível: Gasolina")
    print(f"Valor a pagar: R$ {valor_total:.2f}")
else:
    print("Tipo de combustível inválido. Use A ou G.")

    #Fernando Rossoni Fernandes
