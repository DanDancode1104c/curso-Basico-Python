#Usa el método .get() para acceder a una clave del diccionario de manera segura con un valor por defecto.

#declarando el diccionario
datos = {

'nombre' : "Daniel",
'edad' : 24,
'sexo' : "masculino",
'profesion' : "programador"

}

#buscando la llave para que de la clave especifica del diccionario con .get()
valor = datos.get('nombre')#si llamamos a la llave nombre se muetra su valor

#imprimiendo el valor en pantalla
print(valor)