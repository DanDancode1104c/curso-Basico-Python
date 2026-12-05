# AND Significa y ( & ), y se cumple en cado de que dos condiciones sean True / tambien se puede usar and en lugar de & 

resultado1 = True & True #Devuelve True
resultado2 = True & False #Devuelve False
resultado3 = False & True #Devuelve False
resultado4 = False & False #Devuelve False

# OR significa O ( | ) y se cumple si al menos una de las condiciones es True / tambien se puede usar la palabra or en vez de |

resultado5 = True  | True  #Devuelve True
resultado6 = False | True  #Devuelve True
resultado7 = True  | False #Devuelve True
resultado8 = False | False #Devuelve False

# Not se usa para negar algo

resultado9 = not True #Devuelve Falso (False)
resultado10 = not False #Devuelve Verdadero (True)

print("1- ",resultado1)
print("2- ",resultado2)
print("3- ",resultado3)
print("4- ",resultado4)
print("5- ",resultado5)
print("6- ",resultado6)
print("7- ",resultado7)
print("8- ",resultado8)
print("9- ",resultado9)
print("10- ",resultado10)