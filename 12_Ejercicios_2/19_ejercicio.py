# 19 Usa un while para ir eliminando el último elemento de una lista con .pop() e imprimiéndolo hasta que la lista quede vacía.

# definiendo la lista
 
lista = ['F', 23, 45, 'A', 5, 'D', 24]

# creando el bucle while

# RECUERDA una lista vacia equivale a False y una llena a True

while lista: # Aqui lo que decimos es: mientras la lista sea true ejecuta el codigo de adentro no hace falta poner : while lista == True. 

    dato = lista.pop() # elimina siempre el ultimo elemento de la lista
    print(dato) # imprime en pantalla el elemento eliminado
    
    