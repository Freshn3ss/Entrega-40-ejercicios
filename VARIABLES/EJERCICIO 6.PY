segundos = int(input("Digite la cantidad de segundos: "))

hora = 3600
minuto = 60

horas = segundos // hora
segundosRestantes = segundos % hora
minutos = segundosRestantes // minuto
segundosFinales = segundosRestantes % minuto

print(f"{segundos} segundos equivalen a:")

print(f"{horas} hora(s)")
print(f"{minutos} minuto(s)")
print(f"{segundosFinales} segundo(s)")
