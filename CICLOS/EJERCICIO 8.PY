palabra = input("Digite una palabra o una frase: ")

vocales = 0

for letra in palabra:

    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u" or letra == "A" or letra == "E" or letra == "I" or letra == "O" or letra == "U":

        vocales += 1

print("")
print(f"La palabra contiene {vocales} vocales.")