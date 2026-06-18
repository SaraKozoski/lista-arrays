notas = []
for i in range(30):
    print(f"Digite a nota do aluno {i + 1}: ", end="")
    nota = float(input())
    notas.append(nota)

maior = notas[0]
menor = notas[0]
soma = 0

for nota in notas:
    if nota > maior:
        maior = nota
    if nota < menor:
        menor = nota
    soma += nota

media = soma / len(notas)

abaixo_media = 0
for nota in notas:
    if nota < media:
        abaixo_media += 1

print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
print(f"Média da turma: {media:.2f}")
print(f"Notas abaixo da média:  {abaixo_media}")

