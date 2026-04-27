num_id = input("Digite o número de identificação do aluno: ")
n1 = float(input("Digite a nota da primeira verificação: "))
n2 = float(input("Digite a nota da segunda verificação: "))
n3 = float(input("Digite a nota da terceira verificação: "))
me = float(input("Digite a média dos exercícios: "))

ma = (n1 + (n2 * 2) + (n3 * 3) + me) / 7

print(f"\nID do Aluno: {num_id}")
print(f"Média de Aproveitamento (MA): {ma:.2f}")

#Fernando Rossoni Fernandes

