cantidad = int(input("Digite la cantidad de palabras a ingresar: "))

palabras = []

for i in range(cantidad):
    palabra = input(f"Digite la palabra {i+1}: ")
    palabras.append(palabra)

print("Lista en orden inverso:")

for i in range(len(palabras)-1, -1, -1):
    print(palabras[i])