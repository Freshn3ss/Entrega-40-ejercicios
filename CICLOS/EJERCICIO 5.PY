notas = int(input("Ingrese la cantidad de numeros que desea ingresar: "))

suma = 0

for i in range(notas):
    nota = float(input(f"Ingrese la nota {i+1}: "))
    suma = suma + nota

if notas > 0:
    prom = suma / notas
    print(f"El promedio de notas es de: {prom}")
else:
    print("No se ingresaron notas.")