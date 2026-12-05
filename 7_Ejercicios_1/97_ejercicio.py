#Integración: Pide los datos de un alumno (nombre, 3 notas), calcula el promedio, guárdalo en un diccionario e indica con un condicional si aprobó.

#creando el diccionario vacio que contendra el nombre y las notas
diccionario = {}

#pidiendo los datos al estudiante
nombre = input("Digite su nombre: ")
n1 = float(input("Digite su primera nota: "))
n2 = float(input("Digite su primera nota: "))
n3 = float(input("Digite su primera nota: "))

#creando el promedio
promedio = (n1 + n2 + n3)/3
aprobado = True

#mandando el nombre al diccionario vacio con la funcion update()
diccionario.update({'nombre': nombre})
diccionario.update({'nota 1': n1})
diccionario.update({'nota 2': n2})
diccionario.update({'nota 3': n3})
diccionario.update({'promedio':promedio})


#determinando si aprobo o no 
if promedio < 10.0:
    aprobado == False

#Enviando el dato aprobado o no al diccionario

if aprobado == True:
    diccionario.update({'estatus':"Aprobado"})

else:
    diccionario.update({'estatus':"Aprobado"})

#imprimiendo el diccionario con las notas 
print(diccionario)












