A = []
print("Digite os 20 elementos do vetor:")
for i in range(20):
    print(f"  Elemento {i + 1}: ", end="")
    A.append(float(input()))

S = 0.0
for i in range(10):
    S += (A[i] - A[19 - i]) ** 2

print(f"Valor de S: {S:.4f}")
print()