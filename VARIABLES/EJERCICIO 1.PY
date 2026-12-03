nombre = input("Digite el nombre del empleado: ")

horasTrabajadas = float(input("Digite la cantidad de horas trabajadas: "))

valorHora = float(input("Digite el valor de la hora: "))

salarioTotal = horasTrabajadas * valorHora

print("")
print("Información del empleado")
print(f"Nombre: {nombre}")
print(f"Horas trabajadas: {horasTrabajadas}")
print(f"Valor de la hora: {valorHora}")
print(f"Salario total: {salarioTotal}")