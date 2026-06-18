quantidade = []
preco = []

print("Digite a quantidade e o preço de cada mercadoria (0 a 99):")
for i in range(100):
    print(f"  Mercadoria {i:02d} - Quantidade: ", end="")
    quantidade.append(int(input()))
    print(f"  Mercadoria {i:02d} - Preço R$:    ", end="")
    preco.append(float(input()))

faturamento = 0.0
for i in range(100):
    faturamento += quantidade[i] * preco[i]

print(f"Faturamento mensal total: R$ {faturamento:,.2f}")