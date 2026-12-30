# 28 Crea una función contar_pares(numeros) que reciba una lista de enteros y retorne cuántos son pares.

# creando la funcion contar_pares (pasamos una lista y devuelve la cantidad de pares que hay en ella)

def contar_pares(lista):
   
   contador = 0 # creando un contador para saber cuales son pares

   for dato in numeros:
        if dato % 2 == 0:
            contador += 1
            
   return contador


# creando una lista que almacenara los numeros

numeros = []

# llenando la lista de numeros segun lo que decida el usuario

n = int(input("Digite una cantidad de numeros que desea mandar a la lista: "))

for dato in range(0, n):
    dato = int(input("Digite un dato: "))
    numeros.append(dato)


cantidad_de_pares = contar_pares(numeros) # usando la funcion para contar los pares
print(f"La cantidad de numeros pares en la lista es: {cantidad_de_pares}") # imprimiendo la cantidad de pares