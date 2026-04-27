print("Responda as perguntas abaixo com 'S' para Sim ou 'N' para Não:")

p1 = input("Telefonou para a vítima? ").upper()
p2 = input("Esteve no local do crime? ").upper()
p3 = input("Mora perto da vítima? ").upper()
p4 = input("Devia para a vítima? ").upper()
p5 = input("Já trabalhou com a vítima? ").upper()

# Contando as respostas positivas
respostas = [p1, p2, p3, p4, p5]
sim = respostas.count('S')

if sim == 2:
    classificacao = "Suspeita"
elif 3 <= sim <= 4:
    classificacao = "Cúmplice"
elif sim == 5:
    classificacao = "Assassino"
else:
    classificacao = "Inocente"

print(f"\nResultado da Investigação: {classificacao}")

#Fernando Rossoni Fernandes
