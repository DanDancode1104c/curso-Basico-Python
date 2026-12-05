#Pide un código de usuario y asegúrate de que tenga ceros a la izquierda hasta completar 6 dígitos (.zfill())
      

#zfill sirve para completar con ceros, los espacios a la izquierda que sean menores que n espacios ejemplo si el texto ingresado es menor  que 6 completara el resto con ceros
texto = input("Digite un texto: ")

print(texto.zfill(6))