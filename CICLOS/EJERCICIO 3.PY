numero = int(input("Ingrese el numero del que desea saber su tabla de multiplicar: "))

print("")
print(f"Tabla de multiplicar del {numero}")
print("")

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")