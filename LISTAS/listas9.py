numeros = []

cantidad = int(input("Digite la cantidad de números: "))

for i in range(cantidad):
    numero = int(input("Digite un número: "))
    numeros.append(numero)

mayor = numeros[0]
segundoMayor = numeros[0]

for i in range(len(numeros)):

    if numeros[i] > mayor:
        segundoMayor = mayor
        mayor = numeros[i]

    elif numeros[i] > segundoMayor and numeros[i] != mayor:
        segundoMayor = numeros[i]

print(f"El segundo número mayor es: {segundoMayor}")