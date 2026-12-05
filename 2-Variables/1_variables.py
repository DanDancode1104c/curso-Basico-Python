#definiendo una variable
#una variable es un espacio en memoria que nos permite almacenar un valor, el cual puede ser modificado a lo largo del programa

nombre = "Juan" #asignamos el valor "Juan" a la variable nombre
print(nombre) #imprimimos el valor de la variable nombre

#tambien podemos concatenar variables y valores, por ejemplo:
variable = "hola " + "mundo"
print(variable)

#tambien podemos usar la funcion str() para convertir un valor a tipo string, por ejemplo:
edad = 25
print("Mi edad es: " + str(edad)) #convertimos el valor de la variable edad a tipo string y lo concatenamos con el texto "Mi edad es: "

#concatenar con f-strings, por ejemplo:
nombre = "Juan"
edad = 25
print(f"Mi nombre es {nombre} y tengo {edad} años") #usamos f-strings para concatenar variables y valores en una sola linea de texto

#operadores de pertenencia, por ejemplo:
#el operador in nos permite verificar si un valor se encuentra dentro de una secuencia, como una lista, una tupla o un string
#el operador not in nos permite verificar si un valor no se encuentra dentro de una secuencia, como una lista, una tupla o un string
#ejemplo:

frutas = ["manzana", "banana", "naranja"]
print("manzana" in frutas) #devuelve True, ya que "manzana" se encuentra en la lista frutas
print("pera" not in frutas) #devuelve True, ya que "pera" no se encuentra en la lista frutas   

