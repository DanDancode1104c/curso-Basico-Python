# 33 Crea una función contar_palabras(frase) que reciba un texto, lo divida con .split() y retorne un diccionario con la frecuencia de cada palabra (en minúsculas).



def contar_palabras(frase):

    diccionario = {} # declarando el diccionario
    lista = frase.lower().split(' ') # convirtiendo a minusculas y pasando cada palabra a una lista con .split(' cuando encuentra un espacio ')
    
   
    for dato in lista: # recorriendo la lista con un for

        valor = lista.count(dato) # contando las veces que aparece ese mismo valor en la lista 
        clave = dato # pasando el dato como clave
        diccionario.update({clave:valor}) # pasando la clave / valor al diccionario
    
    return diccionario



cadena = input("Digite una frase para ver cuantas coincidencias hay en ella: ") # pidiendo la frase al usuario

dato = contar_palabras(cadena) # llamando a la funcion contar_palabras
print(dato)