precio = float(input("Digite el precio del producto: "))
descuento = float(input("Digite el porcentaje de descuento: "))

valorDescuento = precio * descuento / 100
precioFinal = precio - valorDescuento

print(f"Precio original:{precio}")
print(f"Descuento aplicado:{valorDescuento}")
print(f"Precio final:{precioFinal}")