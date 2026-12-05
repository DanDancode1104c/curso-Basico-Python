#44.	Pide dos números e imprime cuál de los dos es el mayor, o si son iguales.

num_1 = float(input("Digite un numero: "))
num_2 = float(input("Digite otro numero: "))

if num_1 == num_2: 
    print("Ambos numeros son iguales")

elif num_1 > num_2:
    print("El numero ",num_1," es mayor que el numero ",num_2)

else: 
    print("El numero ",num_2," es mayor que el numero ",num_1)