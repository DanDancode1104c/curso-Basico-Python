# 7 Dada una lista de nombres con espacios extra, recórrela con un for, limpia cada nombre con .strip() y guárdalo en una nueva lista con .append().

# declarando la lista de nombres 

lista = [ ' Andreina ', ' Daniel ', ' Miguel ', ' Santiago ', ' Gina ', ' Dilia '] 

# declarando la segunda lista 

lista_2 = []

# creando el bucle for para quitar los espacios de la lista 

for dato in lista:

    dato = dato.strip() # quitando los espacios en blanco del dato 
    lista_2.append(dato) # guardando ese dato en la lista_2


print(lista_2)
