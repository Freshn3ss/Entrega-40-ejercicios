lado1 = float(input("Ingrese el lado 1: "))
lado2 = float(input("Ingrese el lado 2: "))
lado3 = float(input("Ingrese el lado 3: "))

#profe quise añadirle un verificacion antes de decir que tipo de triangulo es: 

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    if lado1 == lado2 == lado3:
        print("El triangulo es Equilatero.")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("El triangulo es Isosceles.")
    else:
        print("El triangulo es Escaleno.")
else:
    print("Los lados ingresados no forman un triangulo valido.")