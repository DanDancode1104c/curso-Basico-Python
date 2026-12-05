#Pide un sueldo e ingresa un descuento progresivo según el monto.

sueldo = float(input("Digite su sueldo: "))

if sueldo < 250:
    sueldo = sueldo - (sueldo * 10/100)
    print("Su sueldo base menos el 10 %, es de : ", sueldo)   

elif sueldo >= 250 or sueldo <= 500:
    sueldo = sueldo - (sueldo * 15/100)
    print("Su sueldo base menos el 15 %, es de : ", sueldo)

elif sueldo > 500 or sueldo <= 1000:
    sueldo = sueldo - (sueldo * 17/100)
    print("Su sueldo menos el 17%, es de : ",sueldo)

else: 
    sueldo = sueldo - (sueldo * 20/100)
    print("Su sueldo menos el 20%, es de: ",sueldo)