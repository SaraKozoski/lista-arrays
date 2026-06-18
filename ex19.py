B = []
for i in range(10):
    linha = []
    for j in range(20):
        print(f"Digite B[{i}][{j}]: ", end="")
        linha.append(int(input()))
    B.append(linha)

soma = 0
print("5ª linha:", B[4])
for j in range(20):
    soma += B[4][j]

print(f"Somatório da 5ª linha: {soma}")
