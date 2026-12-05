#Pide un texto al usuario y encuentra la posición de una subcadena

#pidiendo una cadena de texto de n longitud
texto = input("Digite un texto: ")
#pidiendo la subcadena que se debe encontrar
subcadena = input("Digite una palabra para buscarla en el texto anterior: ")

#buscando la subcadena en el texto mediante find 
posicion = texto.find(subcadena)

if posicion != -1: 
    print("Excelente, hemos encontrado la palabra que buscabas en la posicion: ",posicion)

else:
    print("No hemos encontrado la palabra que buscabas")




