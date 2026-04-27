preco_unitario = float(input("Preço unitário do produto: "))
quantidade = int(input("Quantidade comprada: "))
dinheiro_recebido = float(input("Dinheiro recebido: "))

valor_total = preco_unitario * quantidade

if dinheiro_recebido >= valor_total:
    troco = dinheiro_recebido - valor_total
    print(f"TROCO = R$ {troco:.2f}")
else:
    falta = valor_total - dinheiro_recebido
    print(f"DINHEIRO INSUFICIENTE. FALTAM R$ {falta:.2f}")

    #Fernando Rossoni Fernandes
