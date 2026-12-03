positivos = 0
negativos = 0
ceros = 0

cantidad = int(input("Digite la cantidad de números que desea ingresar: "))

for i in range(cantidad):

    numero = int(input("Digite un número: "))

    if numero > 0:
        positivos += 1

    elif numero < 0:
        negativos += 1

    else:
        ceros += 1

print("")
print(f"Positivos: {positivos}")
print(f"Negativos: {negativos}")
print(f"Ceros: {ceros}")