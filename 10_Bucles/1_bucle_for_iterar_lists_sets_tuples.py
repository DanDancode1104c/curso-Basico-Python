#en este ejemplo estoy usando listas pero se pueden usar tanmbien tuplas y conjuntos siempre y cuando se defina la forma en la que seran iterados 

#creando las listas que seran recorridas
animales = ["Pez","Oso","Lagarto","Serpiente","Aguila"]
numeros = [12, 13, 46, 54, 34]


#para iterar un for se crea una variable que va a almacenar el valor que encuentre en cada giro, en este caso (animal es la variable)

#recorriendo la lista de animales y mostrandolos en pantalla
 
#  variable       lista
for animal  in  animales: 
    print(animal)

print("--------------------------------------------------------------------")#esto representa un espacio entre los bucles para que se aprecie mejor


#recorriendo la lista pero impromiendo la variable en un mensaje con f-string
#  variable    lista
for animal in animales: 
    print(f'En esta iteracion el animal es: {animal}')

print("--------------------------------------------------------------------")

#recorriendo la lista numeros y multiplicando su valor por 2

for num in numeros :
    resultado = num * 2 
    print(resultado)

print("--------------------------------------------------------------------")

# creando un bucle for anidado utilizando la funcion zip prar iterar ambos bucles a la vez (animales y numeros)
# nota, para hacer esto los bucles deben ser de igual magnitud en cuanto a datos se refiere

for animal, numero in zip(animales, numeros):
    print(f'Recorriendo la lista 1: {animal}')
    print(f'Recorriendo la lista 2: {numero}')


print("--------------------------------------------------------------------")

#forma de recorrer un bucle en un rango determinado con la funcion range, ejemplo:

#    variable        inicio   ,   final                         n, m
for num in    range(   5      ,    10    ):# esto va asi: range(5,10)
 print(num)#muestra los numeros del [5 al 10) sin incluir el 10 (conjunto abierto)


print("--------------------------------------------------------------------")


#forma NO optima de recorrer una lista por su indice
 
for num in range(len(numeros)):
    print(numeros[num]) 

print("--------------------------------------------------------------------")

#forma correcta de recorrer una lista por su indice utilizando la funcion enumerate

for num in enumerate(numeros):
    print(num)# esto muestra el ( indice  ,  valor )

print("--------------------------------------------------------------------")

#tambien podemos acceder al valor o al dato segun desidamos, para eso hacemos lo siguiente

for num in enumerate(numeros):
    indice = num[0]# usamos 0 si queremos acceder al indice
    valor = num[1] # usamos 1 si queremos acceder al valor
    print(f'El indice es {indice} y su valor es {valor}')

print("--------------------------------------------------------------------")

#usando el for - else 

for animal in animales:
 print(animal)
else:
   print("El bucle ha terminado. Bye.")
   

print("--------------------------------------------------------------------")


