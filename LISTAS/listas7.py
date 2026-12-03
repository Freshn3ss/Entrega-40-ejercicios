numeros = int(input("Ingrese la cantidad de numeros: "))

lista = []

for i in range(numeros):
    numero = int(input(f"Ingrese el numero {i+1}: "))
    lista.append(numero)

for i in range(len(lista)):
    for j in range(i + 1, len(lista)):
        if lista[i] > lista[j]:
            aux = lista[i]
            lista[i] = lista[j]
            lista[j] = aux

print(f"Lista ordenada de menor a mayor: {lista}")