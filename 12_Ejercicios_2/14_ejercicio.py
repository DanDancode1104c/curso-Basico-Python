# 14 Usa un for para construir una nueva cadena a partir de una palabra, omitiendo las letras repetidas.

# cadena original

cadena = ""

# cadena final

lista_aux = [] # creando la lista para pasar los datos no repetidos

cadena = input("Digite una frase: ")

cadenita = cadena.lower() # normalizando la cadena de texto a minusculas

for dato in cadenita:

    if dato not in lista_aux:
        
       lista_aux.append(dato) # pasamos cada dato no repetido a una lista

cadena_final = "".join(lista_aux) # pasando la lista de datos validos a una cadena de texto con aux

print(cadena_final)





    

  
