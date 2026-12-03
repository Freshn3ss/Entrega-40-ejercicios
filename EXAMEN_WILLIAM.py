estu = []
nota = []

while True:
    print("")
    print("1. Nombre estudiante y nota del estudiante")
    print("2. Ver datos del estudiante")
    print("3. Cambiar estudiante")
    print("4. Cambiar nota")
    print("5. Eliminar estudiante")
    print("6. Promedio de notas")
    print("7. Salir")
    print("")

    opcion = int(input("Digite una opcion valida: "))

    match opcion:

        case 1:
            print("Usted escogio la opcion Nombre estudiante y nota del estudiante")

            nomEstudiante = input("Digite el nombre del estudiante: ")
            estu.append(nomEstudiante)

            notaEstu = float(input("Digite la nota de ese estudiante: "))
            nota.append(notaEstu)

            print("Se ha registrado la informacion del estudiante")

        case 2:
            print("Usted escogio la opcion Ver informacion del estudiante")

            if len(estu) == 0:
                print("No hay estudiantes registrados")
            else:
                for i in range(len(estu)):
                    print("Estudiante:", estu[i], "- Nota:", nota[i])

        case 3:
            print("Usted escogio la opcion Cambiar estudiante")

            nombreBuscar = input("Digite el nombre del estudiante a cambiar: ")

            for i in range(len(estu)):
                if estu[i] == nombreBuscar:
                    nuevoNombre = input("Digite el nuevo nombre: ")
                    estu[i] = nuevoNombre
                    print("Nombre actualizado")
                    break
            else:
                print("Estudiante no encontrado")

        case 4:
            print("Usted escogio la opcion Cambiar nota")

            nombreBuscar = input("Digite el nombre del estudiante: ")

            for i in range(len(estu)):
                if estu[i] == nombreBuscar:
                    nuevaNota = float(input("Digite la nueva nota: "))
                    nota[i] = nuevaNota
                    print("Nota actualizada")
                    break
            else:
                print("Estudiante no encontrado")

        case 5:
            print("Usted escogio la opcion Eliminar estudiante")

            nombreBuscar = input("Digite el nombre del estudiante a eliminar: ")

            for i in range(len(estu)):
                if estu[i] == nombreBuscar:
                    estu.pop(i)
                    nota.pop(i)
                    print("Estudiante eliminado")
                    break
            else:
                print("Estudiante no encontrado")

        case 6:
            print("Usted escogio la opcion Promedio de notas")

            if len(nota) == 0:
                print("No hay notas registradas")
            else:
                suma = 0

                for i in range(len(nota)):
                    suma += nota[i]

                promedio = suma / len(nota)

                print("El promedio de notas es:", promedio)

        case 7:
            print("Saliendo del programa...")
            break

        case _:
            print("Opcion no valida")