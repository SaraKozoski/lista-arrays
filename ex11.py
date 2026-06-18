vetor1 = []
print("Digite os 10 elementos do vetor:")
for i in range(10):
    print(f"  Elemento {i + 1}: ", end="")
    vetor1.append(float(input()))

vetor2 = []
for i in range(len(vetor1)):
    if i % 2 == 0:
        vetor2.append(vetor1[i] * 3)
    else:
        vetor2.append(vetor1[i] / 2)

print("VETOR 1:", vetor1)
print("VETOR 2:", [round(v, 2) for v in vetor2])