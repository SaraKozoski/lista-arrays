vetor1 = []
print("Digite os 10 elementos do VETOR 1:")
for i in range(10):
    print(f"  Elemento {i + 1}: ", end="")
    vetor1.append(float(input()))

vetor2 = []
print("Digite os 10 elementos do VETOR 2:")
for i in range(10):
    print(f"  Elemento {i + 1}: ", end="")
    vetor2.append(float(input()))

vetor3 = []
for i in range(10):
    vetor3.append(vetor1[i] + vetor2[i])

print("VETOR 1:", " ".join(f"{v:6.1f}" for v in vetor1))
print("VETOR 2:", " ".join(f"{v:6.1f}" for v in vetor2))
print("VETOR 3:", " ".join(f"{v:6.1f}" for v in vetor3))