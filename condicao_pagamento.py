preco_etiqueta = float(input("Digite o preço de etiqueta do produto: "))

print("\n--- Condições de Pagamento ---")
print("1: À vista em dinheiro ou cheque (10% de desconto)")
print("2: À vista no cartão de crédito (15% de desconto)")
print("3: Em duas vezes (Preço normal sem juros)")
print("4: Em duas vezes (Preço normal + 10% de juros)")

opcao = int(input("\nEscolha a condição de pagamento (1-4): "))

if opcao == 1:
    valor_final = preco_etiqueta * 0.90
elif opcao == 2:
    valor_final = preco_etiqueta * 0.85
elif opcao == 3:
    valor_final = preco_etiqueta
elif opcao == 4:
    valor_final = preco_etiqueta * 1.10
else:
    valor_final = None

if valor_final is not None:
    print(f"\nValor final a ser pago: R$ {valor_final:.2f}")
else:
    print("\nOpção de pagamento inválida.")

    #Fernando Rossoni Fernandes
