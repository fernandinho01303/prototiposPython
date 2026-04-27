# Programa 1
nota1 = float(input("Digite a nota 1: "))
nota2 = float(input("Digite a nota 2: "))
nota3 = float(input("Digite a nota 3: "))
nota4 = float(input("Digite a nota 4: "))

media = (nota1 + nota2 + nota3 + nota4) / 4
print(f"Média aritmética: {media:.2f}")

if media >= 7:
    print("Aprovado")
else:
    print("Reprovado")
    #Fernando Rossoni Fernandes#