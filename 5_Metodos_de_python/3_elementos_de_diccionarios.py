diccionario = {

"nombre" : "Daniel",

"apellido" : "Carrasquel",

"subs" : 10000

}

#creando estas variables para meterlas en el diccionario
hermana = "Ailid"
edad = 22

#el metodo keys() nos permite obtener las llaves de un diccionario 

llaves = diccionario.keys()

#el metodo get() nos permite obtener el valor de una llave en especifico

valor_llave = diccionario.get("nombre")

#el metodo clear() nos permite limpiar un diccionario

#clear_diccionario = diccionario.clear()  se queda comentado o si no elimina lo que hay dentro del diccionario

#el metodo pop() nos permite eliminar un elemento de un diccionario

diccionario.pop("apellido")

# el metodo items() nos permite obtener los elementos de un diccionario y que sean iterables

elementos_iterables = diccionario.items()

#con el metodo update subimos a un diccionario una clave valor 

diccionario.update({'signo':"Aries"})
diccionario.update({hermana : edad})

print(diccionario)
print(elementos_iterables)