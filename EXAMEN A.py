nombres = []
tiempos = []

while True:

    print("")
    print("1. Registrar deportista")
    print("2. Mostrar deportistas")
    print("3. Buscar deportista")
    print("4. Mostrar mejor tiempo")
    print("5. Mostrar tiempo promedio")
    print("6. Salir")
    print("")

    opcion = int(input("Digite una opción: "))

    match opcion:

        case 1:

            print("Usted escogió Registrar deportista")

            nombre = input("Digite el nombre del deportista: ")
            nombres.append(nombre)

            tiempo = float(input("Digite el tiempo obtenido: "))
            tiempos.append(tiempo)

            print("Deportista registrado correctamente")

        case 2:

            print("Usted escogió Mostrar deportistas")

            if len(nombres) == 0:
                print("No hay deportistas registrados")

            else:

                for i in range(len(nombres)):
                    print(f"Nombre: {nombres[i]}")
                    print(f"Tiempo: {tiempos[i]}")
                    print("")

        case 3:

            print("Usted escogió Buscar deportista")

            deportistaBuscar = input("Digite el nombre del deportista a buscar: ")

            for i in range(len(nombres)):

                if nombres[i] == deportistaBuscar:

                    print("Deportista encontrado")
                    print(f"Nombre: {nombres[i]}")
                    print(f"Tiempo: {tiempos[i]}")
                    break

            else:
                print("Deportista no encontrado")

        case 4:

            print("Usted escogió Mostrar mejor tiempo")

            if len(tiempos) == 0:
                print("No hay deportistas registrados")

            else:

                mejorTiempo = tiempos[0]
                posicionMejor = 0

                for i in range(1, len(tiempos)):

                    if tiempos[i] < mejorTiempo:
                        mejorTiempo = tiempos[i]
                        posicionMejor = i

                print("")
                print("Mejor tiempo registrado")
                print(f"Nombre: {nombres[posicionMejor]}")
                print(f"Tiempo: {tiempos[posicionMejor]}")

        case 5:

            print("Usted escogió Mostrar tiempo promedio")

            if len(tiempos) == 0:
                print("No hay deportistas registrados")

            else:

                suma = 0

                for i in range(len(tiempos)):
                    suma += tiempos[i]

                promedio = suma / len(tiempos)

                print(f"El tiempo promedio es: {promedio}")

        case 6:

            print("Saliendo del programa.")
            break

        case _:

            print("Opción inválida")