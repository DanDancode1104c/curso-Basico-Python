#Verifica si una entrada contiene únicamente letras (.isalpha())

entrada = input("Digite un texto o un digito: ")

entrada = entrada.isalpha()

if entrada == True:
    print("Usted ha ingresado un texto")

else:
    print("Usted ha digitado un digito")
