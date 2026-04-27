morango_kg = float(input("Quantidade de morangos (Kg): "))
maca_kg = float(input("Quantidade de maçãs (Kg): "))

# Preços base do Morango
if morango_kg <= 5:
    preco_morango = 2.50
else:
    preco_morango = 2.20

# Preços base da Maçã
if maca_kg <= 5:
    preco_maca = 1.80
else:
    preco_maca = 1.50

total_parcial = (morango_kg * preco_morango) + (maca_kg * preco_maca)
total_kg = morango_kg + maca_kg

# Verificação de desconto adicional (10%)
if total_kg > 8 or total_parcial > 25.00:
    total_com_desconto = total_parcial * 0.90
else:
    total_com_desconto = total_parcial

print(f"\nQuantidade adquirida: {total_kg:.2f} Kg")
print(f"Valor total a pagar: R$ {total_com_desconto:.2f}")

#Fernando Rossoni Fernandes
