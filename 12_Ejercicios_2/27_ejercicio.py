# 27 Crea una función limpiar_texto(texto) que quite espacios extremos (.strip()), pase a minúsculas (.lower()) y retorne el resultado.

# pidiendo al usuario una cadena de texto

texto = input("Digite una frase o texto: ")

# definiendo la funcion limpiear texto

def limpiar_texto(texto):
    texto_nuevo = texto.strip() # convirtiendo una cadena a otra pero sin espacios externos
    texto_nuevo = texto_nuevo.lower() # pasando a minuscula la cadena de texto
    return texto_nuevo # retornando el valor resultante para ser llamado posteriormente

# normalizando el texto

texto_final = limpiar_texto(texto) # llamando a la funcion para normalizar el texto

print(texto_final) #imprimiendo el resultado en pantalla