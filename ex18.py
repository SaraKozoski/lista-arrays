A = []
for i in range(15):
    linha = []
    for j in range(25):
        print(f"Digite A[{i}][{j}]: ", end="")
        linha.append(int(input()))
    A.append(linha)

print("\nMatriz A (15 linhas x 25 colunas):")

for i in range(15):
    print(f"Linha {i + 1:2}: ", end="")
for j in range(25):
    print(f"{A[i][j]:3}", end=" ")