#Elimina una clave del diccionario e imprime el valor eliminado usando .pop().

#creando el diccionario
diccionario = {
    'nombre':"Danie",
    'apellido':"Carrasquel",
    'edad':24, 
    'signo': "aries"
    }

#eliminando el signo aries con el metodo pop y guardando su valor en la varible "valor"
valor = diccionario.pop('signo')

#imprimiendo el valor 
print(valor)
#imprimiendo el diccionario
print(diccionario)

