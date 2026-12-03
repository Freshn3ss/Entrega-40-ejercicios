numero = int(input("Digite un número entero positivo: "))

suma = 0

for i in range(1, numero + 1):

    if i % 2 != 0:
        suma += i

print("")
print(f"La suma de los números impares es: {suma}")