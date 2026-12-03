cantidad = int(input("Ingrese la cantidad de elementos para las listas: "))

lista1 = []
lista2 = []
lista3 = []

for i in range(cantidad):
    numero = int(input(f"Ingrese el número {i+1} para la lista 1: "))
    lista1.append(numero)

for i in range(cantidad):
    numero = int(input(f"Ingrese el número {i+1} para la lista 2: "))
    lista2.append(numero)

for i in range(len(lista1)):
    lista3.append(lista1[i])

for i in range(len(lista2)):
    lista3.append(lista2[i])

print(f"Lista 1: {lista1}")
print(f"Lista 2: {lista2}")
print(f"Lista 3 (combinada): {lista3}")