# 17 Recorre las claves de un diccionario con .keys() e imprime solo las que contengan la letra "a".

# creando un diccionario

dic = {

    'arma' : 'espada', 
    'armadura' : 'hierro',
    'heraamienta' : 'pico',
    'posion' : 'curacion'
}

# creando el bucle for para iterar el diccionario

for dato in dic:
    if dato.startswith('a'):
        print(dato)

