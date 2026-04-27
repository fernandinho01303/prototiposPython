# Passo 1: Receber as quatro notas do aluno
# Usamos float() porque as notas podem ter casas decimais (ex: 7.5)
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

# Passo 2: Calcular a média aritmética
media = (nota1 + nota2 + nota3 + nota4) / 4

# Passo 3: Exibir a média formatada com 2 casas decimais
print(f"\nA média do aluno é: {media:.2f}")

# Passo 4: Verificar se o aluno foi aprovado ou reprovado
if media >= 7.0:
    print("Resultado: APROVADO! 🎉")
else:
    print("Resultado: REPROVADO. 📚")

    #Fernando Rossoni Fernandes