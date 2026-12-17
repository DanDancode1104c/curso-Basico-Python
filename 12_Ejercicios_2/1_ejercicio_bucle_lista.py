# crea un programa que llene una lista con el bucle while tras dar un rango determinado e imprime en pantalla

#inicializando la lista 
lista = []

#pidiendo al usuario el tamaño de la lista  y convirtiendolo a un entero

rango = int(input("Digite un rango con un numero entero para determinar el tamaño de la lista : "))

#inicializando un contador

contador = 0 

while contador < rango:
    dato = int(input("Digite un numero: "))
    lista.append(dato)
    contador += 1

print(lista)

