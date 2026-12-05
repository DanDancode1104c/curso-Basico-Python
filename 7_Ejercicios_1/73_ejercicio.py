#Pide una frase con espacios y conviértela en una lista de palabras usando .split().

texto = input("Digite un texto: ")

#convirtiendo el texto a una lista de palabras separadas por espacios en blanco, donde el programa vea espacios en blanco o cualquier parametro que le pasemos
#ejemplo .split("a") donde el metodo vea una "a" va a separar la letra y desparecerla de la lista

texto = texto.split('a')

print(texto)