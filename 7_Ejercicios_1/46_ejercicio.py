# 46.	Evalúa una nota numérica y asigna una letra: A(mayor a 90),B(mayor o igual a 80),C(mayor o igual a 70), D(mayor o igual a 60), E(menor a 60)

num = int(input("Digite su calificacion del 1 al 100: "))

if num >= 90:
    print("Usted alcanzo el literal 'A' ")

elif num < 90 and num >= 80:
    print("Usted alcanzo el literal 'B' ")

elif num < 80 and num >= 70:
    print("Usted alcanzo el literal 'C' ")

elif num < 70 and num >= 60:
    print("Usted alcanzo el literal 'D' ")

else: 
    print("Usted alcanzo el literal 'E' ")

