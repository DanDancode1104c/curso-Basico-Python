# 20 Dada una oración, usa un for para contar cuántas palabras empiezan con mayúscula (.istitle() o [0].isupper()).


# Pidiendo al usuario una oracion 

oracion = input("Digite una oracion: ")

# pasando la oracion a una lista separando cada palabra con el metodo .split

lista = oracion.split(" ")

# declarando el contador para las coinsidencias

contador = 0

# iterando la lista con for para determinar cuantas palabras empiezan por mayuscula

for dato in lista:
    if dato.istitle(): # revisando si el dato comienza con mayuscula utilizando el metodo .istitle() no hace falta poner == True porque la condicion se cumple si resulta verdadero el dato
        contador += 1 # aumentando el contador cuando encuentra una coinsidencia

print(f'La cantidad de palabras que empezaban por mayusculas es de : {contador}')