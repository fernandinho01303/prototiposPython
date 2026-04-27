print("--- Promoção de Carnes Hipermercado Tabajara ---")
print("1 - Filé Duplo")
print("2 - Alcatra")
print("3 - Picanha")

tipo_carne = int(input("\nEscolha o tipo de carne (1, 2 ou 3): "))
quantidade = float(input("Quantidade em Kg: "))
cartao_tabajara = input("A compra será feita no Cartão Tabajara? (S/N): ").upper()

if tipo_carne == 1:
    nome_carne = "Filé Duplo"
    preco_unit = 4.90 if quantidade <= 5 else 5.80
elif tipo_carne == 2:
    nome_carne = "Alcatra"
    preco_unit = 5.90 if quantidade <= 5 else 6.80
elif tipo_carne == 3:
    nome_carne = "Picanha"
    preco_unit = 6.90 if quantidade <= 5 else 7.80
else:
    nome_carne = "Opção Inválida"
    preco_unit = 0

preco_total = quantidade * preco_unit
valor_desconto = 0

if cartao_tabajara == 'S':
    valor_desconto = preco_total * 0.05

valor_a_pagar = preco_total - valor_desconto

if preco_unit > 0:
    print("\n---------- CUPOM FISCAL ----------")
    print(f"Tipo de carne:     {nome_carne}")
    print(f"Quantidade:        {quantidade:.2f} Kg")
    print(f"Preço total:       R$ {preco_total:.2f}")
    print(f"Tipo de pagamento: {'Cartão Tabajara' if cartao_tabajara == 'S' else 'Outros'}")
    print(f"Valor do desconto: R$ {valor_desconto:.2f}")
    print(f"Valor a pagar:     R$ {valor_a_pagar:.2f}")
    print("----------------------------------")
else:
    print("Erro no processamento. Escolha um tipo de carne válido.")

    #Fernando Rossoni Fernandes
