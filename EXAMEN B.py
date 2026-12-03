placa= []
marca= []
año= []
a=0

while True:
    print("")
    print("Menu para un sistema de registro de vehiculos")
    print("")
    print("1. Registrar vehiculo")
    print("2. Mostrar vehiculos")
    print("3. Buscar vehiculo")
    print("4. Mostrar vehiculo mas antiguo")
    print("5. Mostrar año promedio de fabricación")
    print("6. Salir")
    print("")
    
    opcion= int(input("Digite un numero de las opciones del menu: "))
    
    match opcion:
        
        case 1:
            
            print("Usted escogio la opcion Registrar vehiculo")
            print("")
            
            placaAuto= input("Digite la placa del auto: ")
            placa.append(placaAuto)
            
            marcaAuto= input("Digite la marca del auto: ")
            marca.append(marcaAuto)
            
            añoAuto= int(input("Digite el año de fabricacion del auto: "))
            año.append(añoAuto)
            
            print("Se ha registrado de forma correcta el vehiculo")
            print("")
            
        case 2:
            
            print("Usted escogio la opcion Mostrar vehiculos")
            print("")
            
            if len(placa) == 0:
                print("No se ha registrado ningun auto")
                
            else:
                for a in range(len(placa)):
                    print(f"Placa: {placa[a]}")
                    print(f"Marca: {marca[a]}")
                    print(f"Año: {año[a]}")
                    print("")
        
        case 3:
            
            print("Usted escogio la opcion Buscar vehiculo")
            print("")
            
            buscarAuto= input("Digite la placa del auto que desea buscar: ")
            print("")
            
            for a in range(len(placa)):
                if placa[a]== buscarAuto:
                    print("Se ha encontrado el auto")
                    print(f"placa: {placa[a]}")
                    print(f"marca: {marca[a]}")
                    print(f"año: {año[a]}")
                    break
                    print("")
                    
                else:
                    print("El auto no esta registrado intente de nuevo")
                    print("")
                    
        case 4:

            print("Usted escogio la opcion mostrar vehiculo mas antiguo")
            print("")

            if len(año) == 0:
                print("No se han registrado ningun vehiculo")
                print("")

            else:

                menorAño = año[0]
                
            for a in range(1, len(año)):
                if año[a] < menorAño:
                    menorAño = año[a]
                    
            print("Vehiculo encontrado")
            print(f"Placa: {placa[a]}")
            print(f"Marca: {marca[a]}")
            print(f"Año: {año[a]}")
            print("")
            