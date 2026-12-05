#creando una lista con list
lista = list(["Hola","Rey",54])
lista_1 = list([12,11,2,45,1,3,43,13,22])

#creando una lista como de verdad se crea en el campo laboral 

lista_n = []

#usando  la funcion len para saber cuantos datos hay en una lista

resultado = len(lista)

#agregando un elemento a la lista con el metodo append

agregando_con_append = lista.append("Daniel")

#agregando un elemento a la lista con insert (incerta un elemento en una posicion especifica)

agregando_con_insert = lista.insert(2,"Jesus Conde")#lista.insert(posicion , "Dato")   

#aregando una lista a otra lista con el metodo extend

agregando_una_lista_nueva = lista.extend([True, 23.4, "JAJA"])

#eliminando un elemento de la lista por su indice con el metodo .pop

lista.pop(-1)#si colocas -1 se elimina el ultimo dato de la lista -2 el penultimo y asi

#removiendo un elemento de la lista por su valor con el metodo remove
#funciona cuando le pasas el dato y si lo encuentra en la lista lo remueve

lista.remove("Hola")# le pasamos "Hola" que coincide con el elemento 1 de la lista

#Eliminando todos los elementos de la lista con el metodo .clear
#lista.clear() #esta comentado porque nos elimina todos los elementos de la lista

#ordenando todos los elementos de una lista por su orden acendente con sort 

#si usamos el parametro reverse = true se ordena a la inversa lo ya ordenado con sort

#descomentalo y ve lo que hace cada uno
#lista_1.sort()
#lista_1.sort(reverse = True)

#utilizando el metodo reverse para ordenar la lista en orden decendente

lista_1.reverse()

print(lista_1)
print(lista)

#metodo split para separa por partes una lista 

texto = input("Digite un texto: ")
texto_2 = input("Digite un texto: ")

#convirtiendo el texto a una lista de palabras separadas por espacios en blanco, donde el programa vea espacios en blanco o cualquier parametro que le pasemos
#ejemplo .split("a") donde el metodo vea una "a" va a separar la letra y desparecerla de la lista

texto = texto.split('a')
texto_2 = texto_2.split('')#en este caso aisla las palabras cuando encuentra un espacio en blanco entre palabras

print(texto)
