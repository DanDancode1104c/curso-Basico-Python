# 6 Usa un while con un contador para sumar los números del 1 al 50 e imprime el total acumulado.

# declarando la variable contador

contador = 0

# declarando la variable suma para sumar las cantidades 

suma = 0

# declarando la variable resultado

resultado = 0

#creando el bucle while

while contador != 50:

    contador += 1 # incrementando el contador
    suma += 1 # inicializando la suma con 1
    resultado = suma + resultado # sumando el resultado con suma para que se sumen los primeros 50 numeros naturales

    

print(f'El resultado de sumar los primeros 50 numeros naturales es : {resultado}')