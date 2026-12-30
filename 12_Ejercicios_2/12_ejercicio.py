# 12 Recorre una lista de números con un for y crea una lista nueva solo con los números mayores a 10.

# creando una lista vacia. 

lista_1 = []

# creando una lista auxiliar.

lista_aux = []

# llenando la primera lista  con un while


dato = '' # inicializando la variable dato para detener el while

# llenando la primera lista

while dato != 'salir':

    num = int(input("Digite un numero: ")) # pidiendo al usuario un numero
    lista_1.append(num) # pasando el dato a la lista 1
    dato = input("Si desea continuar acumulando numeros digite ENTER, si no digite SALIR: ")
    dato = dato.lower()

for dato in lista_1:
    
    if dato > 10:
        lista_aux.append(dato)
        

     





