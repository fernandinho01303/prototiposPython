salario_contribuicao = float(input("Digite o Salário Contribuição: "))
desconto_previdencia = float(input("Digite o Desconto da Previdência: "))
quantidade_dependentes = int(input("Digite a Quantidade de Dependentes: "))

# Constantes
DEDUCAO_POR_DEPENDENTE = 164.56

# Passo 5: Calcular o Salário Base IR
salario_base_ir = salario_contribuicao - desconto_previdencia - (DEDUCAO_POR_DEPENDENTE * quantidade_dependentes)

# Tabelas e Alíquotas (Conforme a imagem do IRPF 2012)
if salario_base_ir <= 1637.11:
    aliquota = 0
    parcela_deduzir = 0
elif salario_base_ir <= 2453.50:
    aliquota = 0.075
    parcela_deduzir = 122.78
elif salario_base_ir <= 3271.38:
    aliquota = 0.150
    parcela_deduzir = 306.80
elif salario_base_ir <= 4087.65:
    aliquota = 0.225
    parcela_deduzir = 552.15
else:
    aliquota = 0.275
    parcela_deduzir = 756.53

# Calcular o desconto final
desconto_irrf = (salario_base_ir * aliquota) - parcela_deduzir

# Garantir que o imposto não seja negativo
if desconto_irrf < 0:
    desconto_irrf = 0

print(f"\n--- Resultado do Cálculo ---")
print(f"Salário Base IR: R$ {max(0, salario_base_ir):.2f}")
print(f"Alíquota aplicada: {aliquota * 100}%")
print(f"Desconto do Imposto de Renda: R$ {desconto_irrf:.2f}")

#Fernando Rossoni Fernandes
