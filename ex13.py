print("Digite uma frase de até 50 caracteres: ", end="")
frase = input()
frase = frase[:50].upper()
print(f"Frase lida: \"{frase}\"")

brancos = 0
letra_a = 0

for char in frase:
    if char == " ":
            brancos += 1
    if char == "A":
        letra_a += 1

print(f"Quantidade de espaços em branco: {brancos}")
print(f"Quantidade de letra 'A':         {letra_a}")
