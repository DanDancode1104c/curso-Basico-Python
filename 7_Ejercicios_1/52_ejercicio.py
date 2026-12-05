# Crea un sistema de inicio de sesión básico: pide usuario y clave; valida ambos con if/else

user = "Daniel"
password = "30435*Gatos8"


usuario = input("Digite su usuario: ")
contraseña = input("Digite su contraseña: ")

if usuario == user and password == contraseña:
    print("Iniciando sesión, bienvenido !!!")

elif user != usuario or password != contraseña:
    print("Usuario o contraseña incorrectos, intente de nuevo ")