#Verifica si un correo electrónico ingresado termina en .com usando .endswith()

correo = input("Digite su correo electronico: ")

correo = correo.endswith(".com")

if correo == True:
    print("Su correo termina en .com")

else:
    print("Su correo no termina en .com")

