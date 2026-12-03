cantidad = int(input("Ingrese la cantidad de productos que desea registrar: "))

productos = []

for i in range(cantidad):
    producto = input(f"Ingrese el producto {i+1}: ")
    productos.append(producto)

print(f"La lista de compras es:")

for i in range(len(productos)):
    print(f"Producto {i+1}: {productos[i]}")