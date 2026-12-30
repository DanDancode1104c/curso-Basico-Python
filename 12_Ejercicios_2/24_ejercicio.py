# 24 Recorre un texto carácter por carácter con for y reemplaza todos los espacios por guiones bajos (_) en una nueva cadena.

# pidiendo al usuario una cadena de texto

cadena = input("Digite una frase o texto para eliminar los espacios y convertirlos en guiones bajos _ ")

for dato in cadena:
    cadena_nueva = cadena.replace(" ", "_")

print(cadena_nueva)