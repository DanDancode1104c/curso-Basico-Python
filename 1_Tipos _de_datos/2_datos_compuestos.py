#creando una lista (Se pueden modificar)

lista = ["Daniel","Carrasquel",True, 1.77,"Daniel"]
#lista  [   0    ,      1     ,  2 ,   3 ,    4   ]  tienen indice 

#creando una tupla (No se puede modificar)

tupla = ("Daniel","Carrasquel",True,1.77,"Daniel")

#creando un conjunto (set)(no se accede a los elementos por indice, no admite duplicados)

conjunto = {"Daniel","Carrasquel",True,1.77,"Daniel"}
# no tienen un orden aparente 

#creando un diccionario (dict)

diccionario = {
    #clave  :  valor
    #key    :  value
    'nombre': "Daniel",
    'apellido': "Carrasquel",
    'emocionado': True,
    'estatura': 1.77,
    'dato_duplicado': "Daniel"    
}

print(diccionario['nombre']) #forma de imprimir un dato del diccionario
print(lista[3])#para imprimir un dato ya sea en una lista o tupla se usasn []



