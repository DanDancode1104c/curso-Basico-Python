#48.	Pide un año al usuario y determina si es bisiesto (divisible por 4 y no por 100, o divisible por 400).

anio = int(input("Digite un año para determinar si es bisiesto "))
bisiesto = False

#filtro para saber si un año es bisiesto o no

if anio % 4 == 0 and anio % 100 != 0: 
    print("El año ",anio," es bisiesto")    

elif anio % 100 == 0 and anio % 400 == 0:
    print("El año ",anio," es bisiesto")

else: 
    print("El año ",anio," no es bisiesto")



