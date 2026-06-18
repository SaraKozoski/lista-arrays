A = []
print("Digite os 25 elementos do VETOR A:")
for i in range(25):
    print(f"  Elemento {i + 1}: ", end="")
    A.append(float(input()))

B = []
print("Digite os 25 elementos do VETOR B:")
for i in range(25):
    print(f"  Elemento {i + 1}: ", end="")
    B.append(float(input()))

C = []
for i in range(25):
    C.append(A[i])
    C.append(B[i])

print("Vetor A:", A)
print("Vetor B:", B)
print("Vetor C (intercalado):", C)