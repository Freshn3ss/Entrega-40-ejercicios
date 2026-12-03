num1= int(input("Digite un numero: "))
num2= int(input("Digite otro numero: "))
num3= int(input("Digite un ultimo numero: "))

mayor= num1

if num2 > mayor:
    mayor= num2
    
elif num3 > mayor:
    mayor= num3
    
print(f"El numero mayor es: {mayor}")