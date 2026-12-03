compra=int(input("Ingrese el valor de su compra: "))

descuento= 0.10
if compra >= 500000:
    totalDescuento= compra*descuento
    totalPago= compra-totalDescuento
    print("Felicidades ontuvo un descuento aplicado del 10%")
    print(f"El total de su compra es de: {totalPago}")
    
else:
    print(f"No aplica descuento total a pagar {compra}")