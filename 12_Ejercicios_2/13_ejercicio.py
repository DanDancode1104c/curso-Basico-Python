# 13 Dado un diccionario de notas de alumnos, usa .values() en un bucle for para calcular el promedio general.

#declarando el diccionario

diccionario = {

'nota1' : 17,
'nota2' : 18,
'nota3' : 20,
'nota4' : 19

}

# declarando la varible suma 

suma = 0

# creando el bucle for para recorrer el diccionario

for dato in diccionario.values():
    suma += dato # sumando los valores de las notas 

# opteniendo el promedio

promedio = suma/4 # dividiendo entre el total de notas para obtener el promedio

print(f'El promedio general de las calificaciones es de: {promedio} ')