# Solicita un número de 1 a 7 e imprime el día de la semana correspondiente.

dia = int(input("Digite un numero del 1 al 7 para devolver un dia de la semana: "))

if dia > 7 or dia < 1:
    print("Debe digitar un numero entre 1 y 7")

elif dia == 1:
    print("Lunes")

elif dia == 2:
    print("Martes")

elif dia == 3:
    print("Miercoles")

elif dia == 4:
    print("Jueves")

elif dia == 5:
    print("Viernes")

elif dia == 6:
    print("Sabado")

else:
    print("Domingo")