# 10 Dada una frase, sepárala en palabras con .split() y usa un for para imprimir cada palabra junto con su cantidad de caracteres.

#declarando la cadena 

cadena = ''

#pidiendo al usuario una frase 

cadena = input("Digite una frase: ")

# Separando la frase 

lista = cadena.split() # cuando encuentre un espacio vacio separa la cadena de texto (frase que le paso el usuario)

for dato in lista: 
    
    cantidad = len(dato) # contando la cantidad de caracteres del dato especifico
    print(f'La palabra es: {dato} y tiene {cantidad} letras.') # imprimiendo en pantalla el dato mas su cantidad de digitos
