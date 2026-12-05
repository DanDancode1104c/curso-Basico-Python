#Solicita el precio de un producto e imprime el total agregando el 16% de IVA.

costo = float(input("Digite el precio del producto para agregar el IVA: "))

costo_final = costo + (costo*16/100) 

print("El precio final del producto mas el IVA del 16% ""es :",costo_final)