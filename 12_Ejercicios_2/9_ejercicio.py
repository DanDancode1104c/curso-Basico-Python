# 9 Usa un while para pedir un número mayor que 0; si el usuario ingresa algo que no sea dígito (.isdigit()), vuelve a pedirlo.

# declarando una bandera 

bandera = False

#declarando la variable num

num = 0

# declarando el bucle while 

while bandera == False:

  num = input("Digite un numero mayor que 0: ") #pidiendo un numero al usuario
  dato = num.isdigit() #verificando si lo que el usuario registro es un digito o no
  
  if dato == False: # si es negativo o letra le detecta como False debido a que el simbolo - en un negativo es un caracter y no hace falta pasar el numero a entero para comparar
   print("Usted ha digitado un caracter o un numero negativo, vuelva a intentarlo")   
  
  else: # aqui rompemos el bucle pasando la bandera a ser verdadera  y mostrando el numero en pantalla
   bandera = True
   print(f"Usted ha digitado el numero {num}")
   
   
 









  
          