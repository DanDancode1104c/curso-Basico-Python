# 4 Usa un bucle while para pedir palabras hasta que el usuario escriba "salir" (sin importar mayúsculas o minúsculas, usando .lower()).


#definiendo una variable clave para parar el bucle 

clave = 'salir'

#definiendo el bucle while y la variable palabra

palabra = ''

while  palabra != clave:

    palabra = input("Digite una palabra para imprimirla en pantalla: ") #guardando las palabras digitadas por el usuario
    print(palabra) # imprimiendo la variable en pantalla
    palabra = palabra.lower() #convirtiendo la palabra a minuscula

