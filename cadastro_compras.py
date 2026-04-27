print("==========================================")
print("     SISTEMA DE CADASTRO DE COMPRAS       ")
print("        Programador: Fernando      ")
print("==========================================\n")

produtos = []
precos = []

for i in range(1, 6):
    item = input(f"Digite o nome do produto {i}: ")
    valor = float(input(f"Digite o preço de {item}: "))
    produtos.append(item)
    precos.append(valor)

print("\n--- LISTAGEM DE PRODUTOS ---")
for i in range(5):
    print(f"Produto: {produtos[i]:<15} | Preço: R$ {precos[i]:>8.2f}")

total = sum(precos)
print(f"\nTOTAL DA COMPRA: R$ {total:.2f}")
print("\nObrigado por usar nosso sistema!")
#Fernando Rossoni Fernandes
