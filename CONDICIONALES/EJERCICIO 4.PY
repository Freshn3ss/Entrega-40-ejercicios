edad= int(input("Ingrese su edad: "))

if 0 >= edad <= 12:
    print("Usted es un niño")
    
elif 13 >= edad <= 17:
    print("Usted es adolecente")

elif 18 >= edad <= 59:
    print("Usted es un adulto")
    
else:
    print("Usted es un adulto mayor")