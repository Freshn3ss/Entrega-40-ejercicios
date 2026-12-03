estudiantes= []
notas= []
a=0

while True:
    
    print("")
    print("Bienvenido al sistema de registro de estudiantes")
    print("")
    
    print("1. Registrar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Mostrar nota mayor")
    print("5. Mostrar nota menor")
    print("6. Mostrar nota promedio")
    print("7. Salir")
    print("")
    
    opcion= int(input("Ingrese una opcion valida: "))
    
    match opcion:
        
        case 1:
            
            print("Usted escogio la opcion Registrar estudiante")
            print("")
            
            nombreEstu= input("Porfavor digite el nombre del estudiante: ")
            estudiantes.append(nombreEstu)
            
            while True:
                
                notaEstu= float(input("Digite la nota del estudiante: "))
                
                if 0.0 <= notaEstu <= 5.0:
                    notas.append(notaEstu)
                    print("Nota registrada")
                    print("")
                    break
                    
                else:
                    print("Esa nota no es valida")
                    print("")
                    
        case 2:
            
            print("Usted escogio la opcion Mostrar estudiantes")
            print("")
            
            if len(estudiantes) == 0:
                print("No hay registro de notas")
                
            else:
                for a in range(len(estudiantes)):
                    print(f"Estudiante {a+1}:")
                    print(f"Nombre: {estudiantes[a]}")
                    print(f"Nota: {notas[a]}")
                    print("")
                    
        case 3: 
            
            print("Usted escogio la opcion Buscar estudiante")
            print("")
            
            if len(estudiantes) == 0:
                print("No hay estudiantes registrados")
                
            else: 
                
                estuBuscar= input("Digite el nombre del estudiante a buscar: ")
                
                for a in range(len(estudiantes)):
                    if estudiantes[a] == estuBuscar:
                        print("Se encontro al estudiante")
                        print("")
                        print(f"Nombre: {estudiantes[a]}")
                        print(f"Nota: {notas[a]}")
                        print("") 
                        
        case 4: 
            
            print("Usted escogio la opcion Mostrar nota mayor")
            print("")
            
            if len(notas)==0:
                print("No hay registro de notas")
                
            else:
                
                mayorNota= notas[0]
                notaMenor= 0
                
                for a in range(1, len(notas)):
                    if notas[a] > mayorNota:
                        mayorNota = notas[a]
                        notaMayor = a 
                        
                print("Se ha encontrado la mayor nota")
                print("")
                print(f"Nombre: {estudiantes[notaMayor]}")
                print(f"Nota: {notas[notaMayor]}")
                print("")
                
        case 5:
            
            print("Usted escogio la opcion Mostrar nota menor")
            print("")
            
            if len(notas) == 0:
                print("No existe ninguna nota registrada")
                
            else: 
                
                menorNota= notas[0]
                notaMenor=0
                
                for a in range(1, len(notas)):
                    if notas[a] < menorNota:
                        menorNota = notas[a]
                        notaMenor = a
                        
                print("Se ha encontrado la menor nota")
                print(f"Nombre: {estudiantes[notaMenor]}")
                print(f"Nota: {notas[notaMenor]}")
                print("")
                
        case 6: 
            
            print("Usted escogio la opcion Mostrar nota promedio")
            print("")
            
            if len(notas) == 0:
                print("No existen notas registradas")
                
            else: 
                
                suma= 0
                for a in range(len(notas)):
                    suma= suma + notas[a]
                    
                promedio= suma/len(notas)
                
                print(f"El promedio de notas es: {promedio}")
                
        case 7: 
            print("Saliendo del programa")
            break
        
        case _:
            print("Opcion no valida")
            print("")