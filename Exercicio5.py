# Programa 5
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("\nOpções:")
print("1 - Média entre os números digitados")
print("2 - Diferença do maior pelo menor")
print("3 - Produto entre os números digitados")
print("4 - Divisão do primeiro pelo segundo")

escolha = int(input("Digite a sua escolha: "))

if escolha == 1:
    media = (num1 + num2) / 2
    print(f"Resultado (Média): {media}")
elif escolha == 2:
    diferenca = abs(num1 - num2)
    print(f"Resultado (Diferença): {diferenca}")        #Fernando Rossoni Fernandes#
elif escolha == 3:
    produto = num1 * num2
    print(f"Resultado (Produto): {produto}")
elif escolha == 4:
    if num2 != 0:
        divisao = num1 / num2
        print(f"Resultado (Divisão): {divisao}")
    else:
        print("Erro: O segundo número deve ser diferente de zero.")
else:
    print("Erro: Opção inválida.")

    #Fernando Rossoni Fernandes