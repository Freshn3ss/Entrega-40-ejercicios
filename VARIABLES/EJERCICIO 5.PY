numA = int(input("Digite el número A: "))

numB = int(input("Digite el número B: "))

aux = numA
numA = numB
numB = aux

print("")
print("Después del intercambio:")
print(f"Número A: {numA}")
print(f"Número B: {numB}")