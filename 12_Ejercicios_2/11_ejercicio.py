# 11 Crea una lista vacía y usa un while para agregar tareas hasta que tenga 5 elementos (.append()).

# creando la lista 

lista = []

#declarando un contador para detener el while

contador = 0

# declarando el while

while contador != 5:
    lista = input("Agrega una tarea a la lista: ") # pidiendo al usuario una tarea para registrar
    contador += 1 # incrementando el contador
    print(lista) # imprimiendo en pantalla