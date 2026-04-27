codigo = input("Digite o código do aluno: ")
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

# Identificando a maior nota para aplicar peso 4, e peso 3 para as demais
notas = [n1, n2, n3]
notas.sort(reverse=True)

maior_nota = notas[0]
nota2 = notas[1]
nota3 = notas[2]

media = (maior_nota * 4 + nota2 * 3 + nota3 * 3) / 10

situacao = "APROVADO" if media >= 5 else "REPROVADO"

print(f"\nCódigo do Aluno: {codigo}")
print(f"Notas: {n1}, {n2}, {n3}")
print(f"Média Ponderada: {media:.2f}")
print(f"Situação: {situacao}")

#Fernando Rossoni Fernandes

