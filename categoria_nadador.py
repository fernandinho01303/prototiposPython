idade = int(input("Digite a idade do nadador: "))

if 5 <= idade <= 7:
    categoria = "Infantil A"
elif 8 <= idade <= 10:
    categoria = "Infantil B"
elif 11 <= idade <= 13:
    categoria = "Juvenil A"
elif 14 <= idade <= 17:
    categoria = "Juvenil B"
elif idade >= 18:
    categoria = "Adulto"
else:
    categoria = "Idade fora das categorias (menor que 5 anos)"

print(f"Categoria: {categoria}")

#Fernando Rossoni Fernandes
