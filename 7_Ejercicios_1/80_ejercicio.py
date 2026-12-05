#Pide al usuario su nombre y apellido por separado; límpialos de espacios extra, pon la inicial en mayúscula y únelos en una variable.

nombre = input("Digite su nombre: ")
apellido = input("Digite su apellido: ")

#limpiando los espacios en blanco de las variables 
nombre = nombre.strip()
apellido = apellido.strip()


#convirtiendo la primera letra a mayusculas
nombre = nombre.capitalize()
apellido = apellido.capitalize()


#uniendo ambas cadenas en una sola con f-strings (Forma correcta y moderna de concatenar cadenas)
full_name = (f"{nombre}" " " f"{apellido}")

#imprimiendo el nombre completo

print(full_name)
