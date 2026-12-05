#Integración: Pide una cadena de texto al usuario, conviértela a minúsculas, divídela en palabras (.split()) y agrega la primera y la última palabra a una lista.

#creando las listas
lista = []
lista_1 = []

#pidiendo al usuario que digite un texto
texto = input("Digite un texto: ")

texto.lower()#convirtiendo la cadena a minusculas
lista = texto.split()#separando la cadena en partes cuando encuentre un espacio en blanco y enviandolo a la primera lista

#agregando la primera y ultima palabra en la segunda lista 

dato_1 = lista.pop(0)#extrayendo el primer dato de la lista 
dato_2 = lista.pop(-1)#extrayendo el ultimo dato de la lista

#agregando la primera y ultima palabra con el metodo append()

lista_1.append(dato_1)
lista_1.append(dato_2)

#imprimiendo la lista final

print(lista_1)

                                                                                                                                                                    