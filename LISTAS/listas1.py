cantidad = int(input("Ingrese la cantidad de números: "))

numeros = []

for i in range(cantidad):
    numero = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(numero)

mayor = numeros[0]
menor = numeros[0]

for i in range(1, cantidad):
    if numeros[i] > mayor:
        mayor = numeros[i]

    if numeros[i] < menor:
        menor = numeros[i]

print("Lista de números:", numeros)
print("Número mayor:", mayor)
print("Número menor:", menor)