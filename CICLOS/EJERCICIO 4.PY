num = int(input("Ingrese un numero: "))

if num < 0:
  print("Digite un numero positivo")
else:
  fact = 1
  for i in range(1, num + 1):
    fact *= i
  print(f"El factorial de {num} es: {fact}")