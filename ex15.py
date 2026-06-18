VET = []
print("Digite os 20 elementos do vetor:")
for i in range(20):
    print(f"  Elemento {i + 1}: ", end="")
    VET.append(float(input()))

print("Antes:", VET)

n = len(VET)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if VET[j] > VET[j + 1]:
            VET[j], VET[j + 1] = VET[j + 1], VET[j]

print("Depois:", VET)