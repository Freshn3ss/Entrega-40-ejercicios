año = int(input("Digite un año: "))

if año % 4 != 0:
    print(f"El año {año} no es bisiesto.")
elif año % 100 != 0:
    print(f"El año {año} es bisiesto.")
elif año % 400 == 0:
    print(f"El año {año} es bisiesto.")