vetor = []
for i in range(200):
    print(f"Digite o elemento {i + 1}: ", end="")
    vetor.append(float(input()))

print("\nVetor na ordem contrária:")
invertido = []
for i in range(len(vetor) - 1, -1, -1):
    invertido.append(vetor[i])

print(invertido)
