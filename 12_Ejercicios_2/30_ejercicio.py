# 30 Crea una función resumen_alumno(nombre, notas) que calcule el promedio de una lista de notas y retorne un diccionario con nombre, promedio y estado
#  ("Aprobado" si >= 10, sino "Reprobado").

# declarando la lista de notas 
notas = []

# declarando la variable nota
nota = 0

# funcion que permite devolver un diccionario partiendo de un numbre y una lista de notas 
def resumen_alumno(nombre, notas):

    bandera  = "Aprobado" # variable bandera que indica si esta aprobado o no
    sumatoria = 0 # variable que hara la sumatoria de los datos de la lista que le pasemos

    if len(notas) == 0: # condicional por si el usuario no digita nada en las notas
     resumen_notas = {
            'Nombre' : nombre,
            'Promedio' : 0,
            'Estado' : "Sin notas"        
        }
     return resumen_notas


    for dato in notas:

        sumatoria += dato  # sumando la cantidad que esta en la lista
    
    promedio = sumatoria/len(notas) # obteniendo el promedio 

    if promedio < 10:
        bandera = "Reprobado" # si el estudiante tiene un promedio menor a 60 esta reprobado


    resumen_notas = {
        'Nombre' : nombre,
        'Promedio' : promedio,
        'Estado' : bandera
     }
    return resumen_notas # retornando un diccionario con los datos solicitados


nombre = input("Digite su nombre: ")
num_notas = int(input("Digite la cantidad de notas que desea agregar: "))

for date in range(0, num_notas):
    nota = int(input("Digite una nota: "))
    notas.append(nota)


datos = resumen_alumno(nombre, notas) # llamando a la funcion y pasandole los parametros

print(f"El diccionario es: {datos}")




