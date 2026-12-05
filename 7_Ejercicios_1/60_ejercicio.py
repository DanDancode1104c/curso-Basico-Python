#Crea una calculadora básica (+,-, *, /) que tome dos números y un operador en formato texto.

print("********** Calculadora aritmetica **********")
print("Bienvenido a la calculadora ")

print("opcion 1 - Sumar: ")
print("opcion 2 - Restar: ")
print("opcion 3 - Multiplicar: ")
print("opcion 4 - Dividir: ")

opcion = int(input("Digite una opcion para realizar la operacion: "))



if opcion == 1: 
    num_1 = float(input("Digite un numero: "))
    num_2 = float(input("Digite otro numero: "))

    suma = num_1 + num_2

    print("La suma entre el numero ",num_1," y el numero ",num_2," es ",suma)

elif opcion == 2: 
    num_1 = float(input("Digite un numero: "))
    num_2 = float(input("Digite otro numero: "))

    resta = num_1 - num_2

    print("La suma entre el numero ",num_1," y el numero ",num_2," es ",resta)

elif opcion == 3: 
    num_1 = float(input("Digite un numero: "))
    num_2 = float(input("Digite otro numero: "))

    multiplicacion = num_1 * num_2

    print("La multiplicacion entre el numero ",num_1," y el numero ",num_2," es ",multiplicacion)

elif opcion == 4:
    
    num_1 = float(input("Digite un numero: "))
    num_2 = float(input("Digite otro numero: "))

    if num_2 == 0:
        print("No existe la division entre cero, digite otro numero")
        num_2 = float(input("Digite otro numero: "))
        division = num_1 / num_2

    else: 
        division = num_1 / num_2

    print("La division entre el numero ",num_1," y el numero ",num_2," es ",division)

