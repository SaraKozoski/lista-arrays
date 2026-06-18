A = []
for i in range(100):
    print(f"Digite o elemento {i + 1}: ", end="")
    A.append(float(input()))

S = 0.0
count = 0
for i in range(100):
    if A[i] != 0:
        termo = i / A[i]
        S += termo
        if i < A[i]:
            count += 1

print(f"Valor de S: {S:.4f}")
print(f"Termos onde numerador < denominador: {count}")
print()