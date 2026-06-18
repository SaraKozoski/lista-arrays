lista = []
media = 0
for i in range(10):
    nota = float(input("Digite a nota do aluno: "))
    lista = lista + [nota]
    media = media + nota

media = media / 10
print(f"A média da turma é: {media}")

