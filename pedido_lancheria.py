print("--- Cardápio ---")
print("100 - Cachorro quente - R$ 1,20")
print("101 - Bauru simples   - R$ 1,30")
print("102 - Bauru com ovo   - R$ 1,50")
print("103 - Hambúrguer      - R$ 1,20")
print("104 - Cheeseburguer   - R$ 1,30")
print("105 - Refrigerante    - R$ 1,00")

codigo = int(input("\nDigite o código do item: "))
quantidade = int(input("Digite a quantidade: "))

if codigo == 100:
    preco = 1.20
    item = "Cachorro quente"
elif codigo == 101:
    preco = 1.30
    item = "Bauru simples"
elif codigo == 102:
    preco = 1.50
    item = "Bauru com ovo"
elif codigo == 103:
    preco = 1.20
    item = "Hambúrguer"
elif codigo == 104:
    preco = 1.30
    item = "Cheeseburguer"
elif codigo == 105:
    preco = 1.00
    item = "Refrigerante"
else:
    preco = 0
    item = ""

if preco > 0:
    total = preco * quantidade
    print(f"\nItem: {item}")
    print(f"Quantidade: {quantidade}")
    print(f"Total a ser pago: R$ {total:.2f}")
else:
    print("Código inválido.")

    #Fernando Rossoni Fernandes
