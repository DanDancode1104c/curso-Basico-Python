# 29 Crea una función filtrar_por_letra(palabras, letra) que reciba una lista y una letra, y retorne una nueva lista con las palabras que empiezan por esa letra.


# Esta funcion recibe una lista y una letra, luego retorna una lista con los datos que comienzan con la letra seleccionada por el usuario. 

def filtrar_por_letra(lista , letra):
    
    lista_2 = []
    
    for dato in lista:
    
        dato = dato.lower() # pasando el dato string a minusculas
        
        if dato.startswith(letra):
            dato = dato.capitalize() # pasando el dato con su primera letra en mayusculas de nuevo
            lista_2.append(dato) # agregando el dato a la lista nueva
            
    return lista_2


# definiendo la lista que le vamos a pasar a la funcion

lista = []

# definiendo el rango segun las palabras que quiera pasar el usuario

n = int(input("Digite la cantidad de datos que desee pasar a la lista: "))

for dato in range(0, n):
    dato = input("Digite un dato: ")
    lista.append(dato)

letra = input("Digite una letra para filtrar la lista segun esa letra: ")

lista_final = filtrar_por_letra(lista,letra) # pasando los parametros para que la funcion los revise

print(f'La letra {letra} se encuentra en las siguientes palabras de la lista: {lista_final}')


    