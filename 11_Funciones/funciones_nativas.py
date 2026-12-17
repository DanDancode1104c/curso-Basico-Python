# Existen algunas funciones nativas de python como las que vamos a mostrar 

#Definiendo una lista 
numeros = [1, 34, 56, 23, 45, 67, 21]

#Dato para la funcion round
dato = 12.34564678765454


# con la funcion max podemos encontrar el numero mayor en un iterable (lista, tupla)

numero_maximo = max(numeros)
print(f'El numero maximo entre la lista es: {numero_maximo}')

print("<------------------------------------------------------------>")

# con la funcion min podemos encontrar el numero mas bajo de un iterable 

numero_min = min(numeros)
print(f'El numero minimo entre la lista es: {numero_min}')

print("<------------------------------------------------------------>")

# con la funcion round podemos redondear los decimales a un numero o resultado. Se le pasan dos parametros, el (  Dato  ,   numero de decimales deseados )

num = round(dato,3)# si le pasamos el segundo parametro 2 redondea a dos digitos decimales 
print(num)

print("<------------------------------------------------------------>")

# la funcion bool te devuelve False si le pasamos -> datos vacios, none, False, 0 ect / True si le pasamos cualquier dato distinto de los anteriores

funcion_bool = bool([23,45])#retorna True porque le estamos pasando una lista llena de numeros
print(funcion_bool)

print("<------------------------------------------------------------>")

# la funcion All retorna valores True siempre y cuando TODOS los valores que le pasemos sean True 

funcion_all_True = all([243, 45, 6])#porque la lista esta llena retorna True 
print(funcion_all_True)

funcion_all_False = all([0])#retorna False porque la lista tiene valores False ( none, 0, False) 
print(funcion_all_False)

print("<------------------------------------------------------------>")

# con la funcion sum sumamos todos los datos en un iterable 

funcion_sum = sum(numeros)#suma todos los datos de la lista 'numeros'
print(funcion_sum)

#existen muchas mas funciones nativas de python 