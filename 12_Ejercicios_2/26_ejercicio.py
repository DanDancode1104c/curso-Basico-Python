# 26 Usa un while para pedir calificaciones (entre 0 y 100) hasta que el usuario ingrese -1, y al final muestra cuántas ingresó.


# declarando el contador

contador = 0

# declarando una lista para guardar las calificaciones

lista = []

# declarando la variable num

num = 0

while num != -1:

    num = int(input("Digite una calificacion entre 0 y 100: "))
    
    if num > 100:
        print("Debe digitar una calificacion entre 0 y 100, intente de nuevo")

    else:
        lista.append(num)
        contador += 1

print(f"Usted ha ingresado {contador-1} calificaciones.") # use el -1 con el contador para que no agregue como numero al '-1' que se usa para detener el while



    


