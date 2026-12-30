# 8 Recorre un diccionario de productos y precios usando .items() e imprime cada línea formateada.

# declarando el diccionario

diccionario = {

 'nombre' : 'Daniel',
 'apellido' : 'Carrasquel',
 'edad' : '24',
 'carrera' : 'informatica'

 }


# declarando el for para recorrer el diccionario 

for dato in diccionario.items():
    llave = dato[0] # el 0 representa las llaves
    valor = dato[1] # el 1 representa los valores
    print(f'El la llave es: {llave} y su valor es: {valor}')
