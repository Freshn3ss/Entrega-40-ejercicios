cargoEm=[]
nombreEm=[]
identificacion=[]
salarios=[]
a=0

while True:
    print("MENU")
    
    print("1. Registrar empleado")
    print("2. mostrar todos los empleados")
    print("3. buscar empleado por numero de identificacion")
    print("4. mostrar empleado con mayor salario")
    print("5. calcular el promedio salaroial de la empresa ")
    print("6. mostrar empleados que ganen menos de $ 2000000")
    print("7. buscar empleados por cargo")
    print("8. eliminar un empleado por numero de identificacion ")
    print("9. mostrar el empleado con menor salario ")
    print("10. calcular el total de la nomina mensual ")
    print("11. salir")
    
    opcion=int(input("elija una opcion valida: "))
    
    match opcion:
        
        case 1: 
            print("usted eligio la opcion registrar empleado")
            
            nombre=input("ingrese el nombre del empleado: ")
            nombreEm.append(nombre)
            
            numId=int(input("ingrese el numero de identificacion: "))
            identificacion.append(numId)   
            
            emCargo=input("ingrese el cargo del empleado: ")
            cargoEm.append(emCargo) 
            
            salario=float(input("ingrese el salario del empleado:")) 
            salarios.append(salario) 
            
            print("datos registrados")
                 
            
        case 2:
            print("usted eligio la opcion mostrar todos los empleados ")
            
            if len(nombreEm) == 0:
                print("No hay deportistas registrados")
            
            else:
            
                for a in range(len(nombreEm)):
                    print(f"Nombre es: {nombreEm[a]} identificacion es: {identificacion[a]} el cargo es:{cargoEm[a]}")
                   
                    
                    
        case 3:
            print("usted eligio la opcion buscar empleado por numero de ientificacion")
            
            empleadoBuscar=input("ingrese el numero de identificacion del empleado a buscar: ")
            
            for a in range(len(identificacion)):
            
                if identificacion[a] ==empleadoBuscar:
                    print("empleado encontrado")
                    print(f"Nombre: {posicion}, identificacion{posicion}, cargo{posicion} y salario{posicion}")
                    break
            else:
                print("empleado no encontrado")
                    
            
            
            
            
            
            
            
            
            
            
    