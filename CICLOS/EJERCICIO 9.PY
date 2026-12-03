numero = int(input("Digite un número entero positivo: "))

esPrimo = True
if numero <= 1:
    esPrimo = False

else:
    for i in range(2, numero):

        if numero % i == 0:
            esPrimo = False
            break

print("")

if esPrimo:
    print(f"El número {numero} es primo.")

else:
    print(f"El número {numero} no es primo.")