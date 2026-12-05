#45.	Pide una calificación del 0 al 100 e indica si está Aprobado ( calificacion >= 60) o Repro-bado.

calificacion = float(input("Digite su calificacion del 1 al 100 para saber si esta aprobado o reprobado "))

if calificacion < 1 or calificacion > 100:
    print("Debe digitar un numero entre 1 y 100")

elif calificacion >= 60:
    print("Usted esta aprobado")

else: 
    print("Usted ha reprobado")

    