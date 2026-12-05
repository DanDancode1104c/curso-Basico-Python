#Verifica si una entrada ingresada por el usuario contiene únicamente números (.isdigit()).

entrada = input("Digite una cantidad: ")

entrada = entrada.isnumeric()

if entrada == True: 
    print("Usted ha digitado una cantidad")

else:
    print("Usted ha digitado un texto")