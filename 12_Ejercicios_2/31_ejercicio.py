# 31 Crea una función buscar_clave(diccionario, valor_buscado) que recorra un diccionario y retorne la clave asociada a ese valor (o None si no existe).

# diccionario de prueba
diccionario = { 
    'Nombre' : 'Daniel',
    'Edad' : '24',
    'Sexo' : 'Masculino'
    
}

# funcion que busca en un diccionario cierto valor digitado por el usuario y devulve el valor si lo encuentra
def buscar_clave(diccionario, valor_buscado):
    
    for dato in diccionario.items():
        valor = dato[1]
        if valor == valor_buscado:
            return valor_buscado

# digite un valor para buscarlo en el diccionario

valor_buscado = input("Digite el valor que desea buscar: ")
dato = buscar_clave(diccionario, valor_buscado)

print(f"El valor buscado es: {dato}")