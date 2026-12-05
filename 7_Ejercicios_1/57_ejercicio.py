#Pide al usuario que ingrese una fruta y verifica si está en una lista predefinida.

#creando el diccionario con la gama de opciones

dic_frutas = { 

'1' : 'Fresas',
'2' : 'Melon',
'3' : 'Parchita',
'4' : 'Durazno'

} 

print("***** Fruteria Daniel *****")
fruta = input("Digite una fruta a ver si la tengo para usted: ")

if fruta == dic_frutas['1']:
    print("Aqui tiene su kg de fresas")

elif fruta == dic_frutas['2']:
    print("Aqui tiene su kg de melon")

elif fruta == dic_frutas['3']:
    print("Aqui tiene su kg de parchita")

elif fruta == dic_frutas['3']:
    print("Aqui tiene su kg de durazno")

else:
    print("No tengo actualmente esa fruta, puedes pedir otra")