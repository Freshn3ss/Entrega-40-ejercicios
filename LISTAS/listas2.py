suma= 0

numeros=int(input("Digite la cantidad de notas a guardar: "))

cantNotas= []

for i in range (numeros):
    notas=float(input(f"Ingrese la nota {i+1}: "))
    cantNotas.append(notas)
    
for i in range (len(cantNotas)):
    suma= suma+cantNotas[i]
    promedio= suma/numeros
       
print(f"Los valores guardados fueron: {cantNotas}")
print(f"El promedio de las notas es de: {promedio}")