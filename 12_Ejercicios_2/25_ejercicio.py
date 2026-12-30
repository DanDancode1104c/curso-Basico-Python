# 25 Dado un diccionario de inventario (producto: cantidad), usa un for para imprimir qué productos tienen stock menor a 5.


# declarando el diccionario

diccionario = {

    'Harina pan' : 4,
    'Salsa de tomate' : 3,
    'Sal' : 6,
    'Pepitona' : 10
}

# mostrando que productos tiene un stock menor a 5 

for dato in diccionario.items():
    
    value = dato[1] # usando dato[1] para obtener el valor que en este caso representa la cantidad de productos que hay 
    key = dato[0] # usando dato[0] para obtener la llave que en este caso representa a cada producto
    
    if value < 5:
        print(f"Hay que reponer: {key} ya que actualmente hay {value}")

