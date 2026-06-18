A = []
for i in range(100):
    print(f"Digite o elemento {i + 1}: ", end="")
    A.append(float(input()))

somatorio = 0
for elemento in A:
    somatorio += elemento

print(f"Somatório dos 100 elementos: {somatorio}")
