# Programa 6
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))      #Fernando Rossoni Fernandes#

print("\nOpções:")
print("1 - Média entre os dois números.")
print("2 - Diferença do maior pelo menor.")
print("3 - O produto entre os dois números.")

escolha = int(input("Digite a sua escolha: "))

if escolha == 1:
    media = (num1 + num2) / 2
    print(f"Resultado (Média): {media}")
elif escolha == 2:
    diferenca = abs(num1 - num2)
    print(f"Resultado (Diferença): {diferenca}")
elif escolha == 3:
    produto = num1 * num2
    print(f"Resultado (Produto): {produto}")
else:
    print("Erro: Opção inválida.")

    #Fernando Rossoni Fernandes