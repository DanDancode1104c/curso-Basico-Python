# 5 Recorre una cadena con un for y cuenta cuántas vocales tiene.

#definiendo la cadena de texto, la variable vocal y el contador de vocales 

cadena = 'Daniel Carrasquel' 
vocales = 'aeiouáéíóú'
contador = 0

# definiendo el bucle for

for letra in cadena:

    if letra in vocales: #se usa el operador "in" para saber si la letra actual esta en la cadena de vocales
        contador += 1  #incrementa en 1 el contador si encuentra una vocal

# imprimiendo la cantidad de vocales en la cadena de texto  
print(f"En la cadena de texto: {cadena} hay {contador} vocales")
