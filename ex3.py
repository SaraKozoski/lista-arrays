lista = []
media = 0
for i in range(10):
    nota = float(input("Digite a nota do aluno: "))
    lista = lista + [nota]
    media = media + nota 
media = media / 10
print(f"A média da turma é: {media}")
for i in range(10):
    if lista[i] > media:
        print(f"A nota {lista[i]} é maior que a média.")
