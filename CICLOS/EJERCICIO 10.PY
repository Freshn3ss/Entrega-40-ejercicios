cantidadTerminos = int(input("Digite la cantidad de términos: "))

primerNumero = 0
segundoNumero = 1

for i in range(cantidadTerminos):

    print(primerNumero)

    siguienteNumero = primerNumero + segundoNumero
    primerNumero = segundoNumero
    segundoNumero = siguienteNumero