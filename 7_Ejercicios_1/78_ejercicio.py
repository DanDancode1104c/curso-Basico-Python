#Pide un correo electrónico, elimina los espacios en los extremos con el metodo .strip, conviértelo a minúsculas y valida si contiene una @.

#pidiendo el correo al usuario
correo = input("Digite un correo electronico: ")

#quitando los espacios con el metodo .strip

correo = correo.strip()

#verificando mediante un condicional que tenga arroba el correo

#si usamos la palabra reservada in python busca en la variable si lo que esta entre comillas esta tambien en la variable
if "@" in correo:
    print("El correo que usted ha digitado es valido: ",correo)

else:
    print("El correo que usted ha digitado no posee '@' ")