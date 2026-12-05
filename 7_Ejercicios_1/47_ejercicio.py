#47.	Solicita tres números e imprime el mayor de los tres

num_1 = float(input("Digite un numero: "))
num_2 = float(input("Digite un numero: "))
num_3 = float(input("Digite un numero: "))

if num_1 > num_2 and num_2 > num_3:
    print("El numero mas grande es: ",num_1)

elif num_2 > num_1 and num_2 > num_3:
    print("El numero mas grande es: ",num_2)

else:
    print("El numero mas grande es: ",num_3)

    