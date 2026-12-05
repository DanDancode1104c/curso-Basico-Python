# Pide una palabra y pásala a mayúsculas si su longitud es menor a 5 caracteres, o a minúsculas si es mayor

texto = input("Digite una palabra: ")

#miediendo la longitud de la cadena con la funcion len
num = len(texto)

#condicional para saber si va en mayusculas o minusculas
if num < 5:
    texto = texto.upper()
    print(texto)

else: 
    texto = texto.lower()
    print(texto)

