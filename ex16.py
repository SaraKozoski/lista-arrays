A = []
print("Digite os 128 elementos do vetor:")
for i in range(128):
    print(f"  Elemento {i + 1}: ", end="")
    A.append(int(input()))

print("Digite a chave K a buscar: ", end="")
K = int(input())

encontrado = False
for i in range(len(A)):
    if A[i] == K:
        print(f"Chave {K} encontrada na posição {i}")
        encontrado = True
        break

if not encontrado:
    print(f"CHAVE {K} NÃO ENCONTRADA")