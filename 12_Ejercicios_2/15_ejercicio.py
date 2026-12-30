# 15 Usa un while para simular un menú simple (1. Saludar, 2. Mostrar lista, 3. Salir) que se repita hasta elegir salir.

# definiendo la variable dato

dato = 0 

# creando lista

lista = ['Daniel', 'Dios', 'Jesus']

# creando el bucle while

while dato != 3:

    print("********** MENU **********")
    print(" Elige una opcion ")
    print("1) Saludar")
    print("2) Mostrar lista")
    print("3) Salir")
    
    dato = int(input("Digite el numero de la opcion a elegir: "))

    if dato == 1:
        print("Hola a todosssss !!!")
    elif dato == 2:
        print(lista)


