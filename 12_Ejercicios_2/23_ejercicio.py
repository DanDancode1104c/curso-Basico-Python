# 23 Dada una lista con elementos duplicados, usa un for para construir otra lista sin duplicados usando in y .append().

# declarando la lista llena de elementos

lista = ['a', 1, 2, 'a', 1, 2, 3, 'a', 'z', 'z', 5, 3, 2, 'z']

# declarando la lista vacia para normalizar la primera lista

lista_limpia = []

# declarando el bucle for para normalizar la primera lista

for dato in lista:
    if dato not in lista_limpia: # verifica si el dato actual de la lista 1 esta o no en la lista 2 y solo lo agrega si no lo encuentra
        lista_limpia.append(dato) # metiendo el dato en la lista nueva con el metodo .append


print(lista_limpia)