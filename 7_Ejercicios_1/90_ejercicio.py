#Pide un elemento al usuario e indica si se encuentra dentro de una lista predefinida usando in.

lista = ['hierro','oro','diamante','esmeralda','carbon']

#pidiendo al usuario un mineral para saber si esta en la lista
dato = input("Digite un mineral de minecraft para saber si esta en la lista: ")

#guardando la respuesta de date en la variable n
n = dato in lista 

if n == True:
    print("El dato que usted digito se encuentra en la lista")

else: 
    print("El dato que usted digito no se encuentra en la lista")