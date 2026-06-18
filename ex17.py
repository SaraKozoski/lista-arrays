import math
A = []
print("Digite os 128 elementos do vetor (já ordenado):")
for i in range(128):
    print(f"  Elemento {i + 1}: ", end="")
    A.append(int(input()))

print("Digite a chave K a buscar: ", end="")
K = int(input())

print(f"Máximo de comparações esperado: {int(math.log2(128))} (log2(128))")

inicio = 0
fim = len(A) - 1
comparacoes = 0
encontrado = False

while inicio <= fim:
    meio = (inicio + fim) // 2
    comparacoes += 1
    if A[meio] == K:
        print(f"Chave {K} encontrada na posição {meio} após {comparacoes} comparações")
        encontrado = True
        break
    elif A[meio] < K:
        inicio = meio + 1
    else:
        fim = meio - 1

if not encontrado:
    print(f"CHAVE {K} NÃO ENCONTRADA após {comparacoes} comparações")
