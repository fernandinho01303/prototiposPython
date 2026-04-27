# Programa 7
salario = float(input("Digite o salário do funcionário: R$ "))

if salario < 500.00:
    novo_salario = salario * 1.30
    print(f"Salário reajustado: R$ {novo_salario:.2f}")
else:
    print("O funcionário não tem direito ao aumento.")
    #Fernando Rossoni Fernandes#