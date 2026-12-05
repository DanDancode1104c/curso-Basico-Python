#Agrega una nueva clave-valor a un diccionario y actualiza una existente con .update().

#definiendo el diccionario
datos = {'nombre' : "Daniel" , 'edad' : 24 , 'sexo' : "masculino" , 'profesion' : "programador"}

#agregando una clave valor con el metodo  .update()
datos.update({'signo':'Aries'})#se pueden colocar mas mediante comas no solo se le puede pasar 1 

#imprimiendo el diccionario con el metodo items
print(datos.items())
