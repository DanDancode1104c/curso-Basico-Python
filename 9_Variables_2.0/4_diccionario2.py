#creando un diccionario con la funcion dict (con la funcion dict, list, set y tuple podemos crear un diccionario, lista, tupla, funcion vacios para almacenar variables)

diccionario_1 = dict(nombre = "Daniel" , apellido = "Carrasquel" )

#RECUERDA las listas no pueden ser claves de forma COMUN y si usamos frozenset podemos meter conjuntos a un diccionario
                   
#                                   clave                   valor 
diccionario_2 = {frozenset(["nombre" , "apellido"]): "Daniel Carrasquel" }

#creando un diccionario con el metodo .fromkeys()

diccionario_3 = dict.fromkeys("ABCD")# como aun no se le pasa ningun valor aparece 'none' y toma cada letra del texto como si fuera una clave

#Este es otro ejemplo de lo que hace fromkeys con los valores

diccionario_4 = dict.fromkeys("ABCDE" , "Dato1")#cada letra de la convierte en una clave del mismo valor "Dato1"

#con fromkeys nos permite meter una una lista en un diccionario siendo clave de un mismo valor

diccionario_5 = dict.fromkeys(["nombre" , "apellido"] , "no lo se aun " )

print(diccionario_5)
