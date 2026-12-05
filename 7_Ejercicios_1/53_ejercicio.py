#Pide un número y verifica si es múltiplo de 3 y de 5 al mismo tiempo

num = int(input("Digite un número: "))

if num % 3 == 0 and num % 5 == 0:
    print("El numero ",num," es multiplo de 3 y de 5 al mismo tiempo")

else: 
    print("El numero ",num," no es multiplo de 3 y 5 a la vez")