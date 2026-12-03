num1= int(input("Ingrese un numero: "))
num2= int(input("Ingrese otro numero: "))

operacion= input("Que operacion desea hacer?: ")

if operacion== "suma":
    print(f"La suma de sus numeros es de {num1+num2}")
    
elif operacion == "resta":
    print(f"La resta de sus numeros es de {num1-num2}")
    
elif operacion == "multiplicacion":
    print(f"La multiplicacion de sus numeros es de {num1*num2}")
    
elif operacion == "division":
    print(f"La division de sus numeros es de {num1/num2}")
    
else:
    print("No escogio una opcion valida")