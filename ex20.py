tabela = []
for i in range(4):
    linha = []
    for j in range(5):
        print(f"Digite tabela[{i}][{j}]: ", end="")
        linha.append(float(input()))
    tabela.append(linha)

total_geral = 0

print(f"\n{'':10} {'Col1':>7} {'Col2':>7} {'Col3':>7} {'Col4':>7} {'Col5':>7} {'Soma':>8}")
print("-" * 60)
for i in range(4):
    soma_linha = 0
    for j in range(5):
        soma_linha += tabela[i][j]
    total_geral += soma_linha
    valores = " ".join(f"{tabela[i][j]:7.1f}" for j in range(5))
    print(f"Linha {i + 1}:   {valores} {soma_linha:>8.1f}")

print("-" * 60)
print(f"Total geral: {total_geral:.1f}")