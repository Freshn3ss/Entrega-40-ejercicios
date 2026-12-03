placas = []
marcas = []
año = []

while True:

    print("")
    print("1. Registrar vehículo")
    print("2. Mostrar vehículos")
    print("3. Buscar vehículo")
    print("4. Mostrar vehículo más antiguo y más reciente")
    print("5. Mostrar año promedio de fabricación")
    print("6. Cambiar informacion de un vehiculo")
    print("7. Eliminar vehiculo")
    print("8. Salir")
    print("")

    opcion = int(input("Digite una opción: "))

    match opcion:

        case 1:
            print("Usted escogió Registrar vehículo")

            placa = input("Digite la placa: ")
            placas.append(placa)

            marca = input("Digite la marca: ")
            marcas.append(marca)

            anio = int(input("Digite el año de fabricación: "))
            año.append(anio)

            print("Vehículo registrado correctamente")

        case 2:
            print("Usted escogió Mostrar vehículos")

            if len(placas) == 0:
                print("No hay vehículos registrados")
            else:
                for i in range(len(placas)):
                    print("Placa:", placas[i])
                    print("Marca:", marcas[i])
                    print("Año:", año[i])
                    print("")

        case 3:
            print("Usted escogió Buscar vehículo")

            placaBuscar = input("Digite la placa a buscar: ")

            for i in range(len(placas)):
                if placas[i] == placaBuscar:
                    print("Vehículo encontrado")
                    print("Placa:", placas[i])
                    print("Marca:", marcas[i])
                    print("Año:", año[i])
                    break
            else:
                print("Vehículo no encontrado")

        case 4:
            print("Usted escogió Mostrar vehículo más antiguo y más reciente")

            if len(año) == 0:
                print("No hay vehículos registrados")
                
            else:
  
                menorAño = año[0]
                posicionMenor = 0

                mayorAño = año[0]
                posicionMayor = 0

                for i in range(1, len(año)):

                    if año[i] < menorAño:
                        menorAño = año[i]
                        posicionMenor = i

                    if año[i] > mayorAño:
                        mayorAño = año[i]
                        posicionMayor = i

                print("")
                print("Vehículo más antiguo:")
                print("Placa:", placas[posicionMenor])
                print("Marca:", marcas[posicionMenor])
                print("Año:", año[posicionMenor])

                print("")
                print("Vehículo más reciente:")
                print("Placa:", placas[posicionMayor])
                print("Marca:", marcas[posicionMayor])
                print("Año:", año[posicionMayor])

        case 5:
            print("Usted escogió Mostrar año promedio de fabricación")

            if len(año) == 0:
                print("No hay vehículos registrados")
            else:

                suma = 0

                for i in range(len(año)):
                    suma += año[i]

                promedio = suma / len(año)

                print("El año promedio es:", promedio)
                
        case 6:
            
            print("Usted escogio la opcion Cambiar informacion de un vehiculo")
            
            if len(placas) == 0:
                print("No existe ningun vehiculo registrado")
                
            else:
                
                autoBuscar= input("Digite la placa del vehiculo para actualizar la informacion: ")
                for i in range(len(placas)):
                    if placas [i] == autoBuscar:
                        nuevaPlaca= input("Digite la placa del nuevo vehiculo: ")
                        placas[i] = nuevaPlaca
                        nuevaMarca= input("Digite la nueva marca del vehiculo: ")
                        marcas[i] = nuevaMarca
                        nuevoAño= int(input("Digite el nuvo año de fabricacion: "))
                        año[i] = nuevoAño
                    
                print("Informacion actualizada")
                print("")
                
        case 7: 
            
            print("Usted eligio la opcion Eliminar vehiculo")
            
            if len(placas) == 0:
                print("No hay ningun vehiculo registrado")
                
            else: 
                
                eliminarAuto= input("Ingrese la placa del vehiculo que desea eliminar: ")
                
                for i in range(len(placas)):
                    if placas[i] == eliminarAuto:
                        placas.pop(i)
                        marcas.pop(i)
                        año.pop(i)
                        break
                
                print("Se ha eliminado el vehiculo")
                     
        case 8:
            print("Saliendo del programa...")
            break

        case _:
            print("Opción inválida")
            
            
            