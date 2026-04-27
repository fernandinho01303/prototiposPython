# Programa 2
nota1 = float(input("Digite a nota 1: "))
nota2 = float(input("Digite a nota 2: "))

media = (nota1 + nota2) / 2
print(f"Média aritmética: {media:.2f}")

if 0.0 <= media < 4.0:
    print("Mensagem: Reprovado")
elif 4.0 <= media < 7.0:
    print("Mensagem: Exame")
elif 7.0 <= media <= 10.0:
    print("Mensagem: Aprovado")
    #fernando Rososni Fernandes#