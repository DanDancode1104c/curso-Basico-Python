#35.	Solicita al usuario su usuario y contraseña, y verifica mediante operadores and si coinciden con valores fijos en el código.

contrasenia  = "30435*Gatos8"
usuario = "Carrancho"

usuario_act = input("Digite su usuario: ")
contrasenia_act = input("Digite su contraseña: ")

if usuario == usuario_act and contrasenia == contrasenia_act: 
    print("Iniciando sesion... yupi")

else: 
    print("Usuario o contraseña incorrectos")