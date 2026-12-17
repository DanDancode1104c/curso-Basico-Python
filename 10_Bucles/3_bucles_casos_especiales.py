#definiendo una lista con frutas
frutas = ["Banana","Pera","Cambur","Manzana","Naranja","Granada","Uva"]

#definiendo una cadena de texto
cadena = "Hola Daniel"

#definiendo la ultima lista

numeros = [1, 23, 24, 56, 43, 56, 80, 75]

#utilizando la funcion continue para saltarse un dato de la lista,tupla,conjunto, diccionario ect

for fruta in frutas: 
   if fruta == 'Naranja':
      continue #usamos continue para parar la iteracion en 'Naranja' y seguir con el bucle(siegue ejecutando el resto del codigo)
   print(f'La fruta actual es: {fruta}')

print("----------------------------------------------------------")

for fruta in frutas:
   if fruta == 'Manzana':
      break #el break rompe el bucle si encuentra cierto dato y ya no ejecuta mas el bucle 
   print(f'La fruta actual es: {fruta}')
   
print("----------------------------------------------------------")

#iterando un bucle en una cadena de texto 

for letra in cadena:
   print(letra)#muestra cada letra de la cadena

print("----------------------------------------------------------")

#creando un bucle for en una sola linea

# esta es la forma de decir que la variable x sera multiplicada por 2 en cada numero de lista (podemos hacer las operaciones basicas  / , **,  * , + , - )
numeros_duplicados = [x*2 for x in numeros] 
print(numeros_duplicados)