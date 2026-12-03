numeros= int(input("Digite la cantidad de numeros a ingresar: "))

cantNumeros= []

for i in range (numeros):
    buscar= int(input(f"Digite el numero para la posicion {i+1}: "))
    cantNumeros.append(buscar)

investigar= int(input("Ingrese el numero que desea verificar dentro del arreglo: "))

encontrado= False

for i in range (len(cantNumeros)):
    if cantNumeros[i] == investigar:
        print(f"El numero {investigar} se encuantra dentro del arreglo en la posicion {i}")
        encontrado= True
        
if encontrado == False:
    print(f"El numero {investigar} no se encuentra dentro del arreglo")