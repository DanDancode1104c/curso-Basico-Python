# 21 Crea un diccionario vacío y usa un for sobre una lista de 4 frutas para guardar cada fruta como clave y su longitud como valor.

# definiendo las 4 frutas

lista = ['Fresa', 'Cambur', 'Uva', 'Durazno']

# creando un diccionario vacio 
diccionario = {}

# creando el bucle for 

for dato in lista:
    longitud = len(dato) # contando la longitud del dato 
    diccionario.update({dato : longitud}) # introduciendo la clave : valor al diccionario

print(diccionario)# imprimiendo el diccionario completo