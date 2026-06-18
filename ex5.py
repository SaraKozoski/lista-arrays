vetor = []
for i in range(100):
    print(f"Digite o elemento {i + 1}: ", end="")
    vetor.append(int(input()))

posicoes = []
for i in range(len(vetor)):
    if vetor[i] == 30:
        posicoes.append(i)

if posicoes:
    print(f"Valor 30 encontrado nas posições: {posicoes}")
else:
    print("Valor 30 não encontrado no vetor.")

