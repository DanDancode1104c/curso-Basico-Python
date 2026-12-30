# 3  Usa un for con range() para imprimir los números del 1 al 20 y muestra si cada uno es par o impar.

#definiendo el bucle for con rango del 1 al 20

for numero in range(1, 21): #use el 21 como rango final para que en pantalla imprima hasta el 20 

    if numero%2 == 0: #condicional para determinar si la variable numero es par o no en esa iteracion
        
        print(f"Este numero es PAR:   {numero}") #deje mas espacio en el comentado para que se vean bien ajustados los numeros
    else:
        
        print(f"Este numero es IMPAR: {numero}")

