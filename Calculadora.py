while True:
    print("")
    print("Bienvenido a su calculadora basica")
    print("")

    print("Elija una de las siguientes opciones: ")
    print("")
    print("1. SUMA")
    print("2. RESTA")
    print("3. MULTIPLICACION")
    print("4. DIVISION")
    print("5. POTENCIA")
    print("6. SALIR")
    print("")

    opcion = int(input("¿Que opcion elije?: "))

    match opcion:

        case 1:
            print("Usted ha elegido la opcion SUMA")

            suma = 0
            numeros = int(input("Digite la cantidad de numeros que desea SUMAR: "))
            cantNumeros = []

            for i in range(numeros):
                nueva = float(input(f"Digite el numero de la posicion {i+1}: "))
                cantNumeros.append(nueva)

                suma = suma + cantNumeros[i]

            print(f"Los numeros ingresados fueron {cantNumeros}")
            print(f"La suma de los numeros ingresados es {suma}")

        case 2:
            print("Usted ha elegido la opcion RESTA")

            numeros = int(input("Digite la cantidad de numeros que desea RESTAR: "))
            cantNumeros = []

            for i in range(numeros):
                nueva = float(input(f"Digite el numero de la posicion {i+1}: "))
                cantNumeros.append(nueva)

            resta = cantNumeros[0]

            for i in range(1, len(cantNumeros)):
                resta = resta - cantNumeros[i]

            print(f"Los numeros ingresados fueron {cantNumeros}")
            print(f"El resultado de la resta es: {resta}")

        case 3:
            print("Usted ha elegido la opcion MULTIPLICACION")

            numeros = int(input("Digite la cantidad de numeros que desea MULTIPLICAR: "))
            cantNumeros = []
            multiplicacion = 1

            for i in range(numeros):
                multi = float(input(f"Ingrese el numero de la posicion {i+1}: "))
                cantNumeros.append(multi)

                multiplicacion = multiplicacion * cantNumeros[i]

            print(f"Los numeros ingresados fueron {cantNumeros}")
            print(f"El resultado de la multiplicacion es: {multiplicacion}")

        case 4:
            print("Usted ha elegido la opcion DIVISION")

            numeros = int(input("Digite la cantidad de numeros que desea DIVIDIR: "))
            cantNumeros = []

            for i in range(numeros):
                nueva = float(input(f"Ingrese el numero de la posicion {i+1}: "))
                cantNumeros.append(nueva)

            division = cantNumeros[0]

            for i in range(1, len(cantNumeros)):
                division = division / cantNumeros[i]

            print(f"Los numeros ingresados fueron {cantNumeros}")
            print(f"El resultado de la division es: {division}")

        case 5:
            print("Usted ha elegido la opcion POTENCIA")

            base = float(input("Digite la base: "))
            exponente = int(input("Digite el exponente: "))

            resultado = 1

            for i in range(exponente):
                resultado = resultado * base

            print(f"{base} elevado a {exponente} es igual a {resultado}")

        case 6:
            print("Saliendo del programa")
            break

        case _:
            print("No ha seleccionado una opcion valida")