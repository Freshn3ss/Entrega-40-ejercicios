pares= 0
impares= 0

numeros=int(input("Digite la cantidad de numeros que desea ingresar: "))

cantNumeros= []

for i in range (numeros):
    verificar=int(input(f"Digite el numero que sera el {i+1}: "))
    cantNumeros.append(verificar)
    
for i in range (len(cantNumeros)):
    if cantNumeros [i] % 2 == 0:
        pares+=1
        
    else:
        impares+=1
        
print (f"Los numeros guardados son: {cantNumeros}")
print (f"Pares: {pares}")
print (f"Impares: {impares}")