# Diseña un menú simple: 1. Sumar, 2. Restar. Solicita la opción y ejecuta la operación con 2 números ingresados.

#Saludo inicial y menu de opciones
print("***** Bienvenido a la calculadora basica de sumas y restas *****")
print("opcion 1 Sumar: ")
print("opcion 2 Restar: ")
print("opcion 3 Salir: ")
opcion = int(input("Digite una opcion: "))

#usando if else para la gama de opciones

#sumando
if opcion == 1:
    num_1 = float(input("Digite un numero: "))
    num_2 = float(input("Digite otro numero: "))
    suma = num_1 + num_2
    print("La suma de ",num_1," y de ",num_2," es: ",suma)

elif opcion == 2:
    num_1 = float(input("Digite un numero: "))
    num_2 = float(input("Digite otro numero: "))
    resta = num_1 - num_2
    print("La resta de ",num_1," y de ",num_2," es: ",resta)

else: 
    print("Hasta luego amigo, pronto volveremos a calcular =) =) =)")

