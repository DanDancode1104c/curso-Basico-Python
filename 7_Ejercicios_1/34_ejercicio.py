#34.	Solicita dos números y evalúa si el primero es divisible entre el segundo sin dejar residuo.

num_1 = float(input("Digite un numero: "))
num_2 = float(input("Digite otro numero: ")) 

if num_1 % num_2 == 0:
    print("El numero ",num_1, " es divisible entre el numero ",num_2)

else :

    print("Ambos numeros no son divisibles de forma exacta")