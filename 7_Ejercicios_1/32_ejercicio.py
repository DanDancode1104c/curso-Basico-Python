# Solicita al usuario dos palabras y compáralas mediante ==.

palabra_1 = input("Digite una palabra ")
palabra_2 = input("Digite otra palabra para ser comparada ")

conclusion = palabra_1 == palabra_2

if conclusion == True :
    print("Ambas palabras son iguales ")

else: 
    print("Las palabras que usted digito son diferentes ")