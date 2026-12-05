#38.	Pide al usuario el valor de un producto y la cantidad comprada; calcula el total a pagar

costo_producto = float(input("Digite el costo del producto A en $: "))
cantidad = int(input("Digita la cantidadque compro del producto A: "))

total = costo_producto * cantidad 

print("El total a pagar por la cantidad del producto A indicada es de ", total," $")