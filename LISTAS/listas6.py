numeros = int(input("Ingrese la cantidad de numeros que vamos a usar: "))

cantNumeros = []

for i in range(numeros):
    repetidos = int(input(f"Digite el numero que va en el {i+1}: "))
    cantNumeros.append(repetidos)

sinRepetir = []

for i in range(len(cantNumeros)):

    existe = False

    for j in range(len(sinRepetir)):
        if cantNumeros[i] == sinRepetir[j]:
            existe = True

    if existe == False:
        sinRepetir.append(cantNumeros[i])

print(f"Lista original: {cantNumeros}")
print(f"Lista sin repetidos: {sinRepetir}")