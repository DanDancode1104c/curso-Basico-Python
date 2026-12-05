#Solicita la edad y calcula el precio de una entrada de cine: Niños (<12) $5, Adultos $10, Adultos Mayores (< 60) $7.

edad = int(input("Digite su edad para calculcar el precio de la entrada: "))

if edad <= 12:
    print("El costo de su entrada es de 5$ ")

elif edad > 12 and edad < 60:
    print("El costo de su entrada es de 10$ ")

else:
    print("El costo de su entrada es de 7$ ")