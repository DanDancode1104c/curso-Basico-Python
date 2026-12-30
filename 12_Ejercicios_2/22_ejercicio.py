# 22 Usa un while para adivinar un número secreto del 1 al 10, dándole pistas de "más alto" o "más bajo" y contando los intentos.

# declarando el numero secreto y el dato

NUM = 3
dato = 0

# contador de intentos

contador = 0

# saludo

print("Encuentra el numero secreto entre 1 y 10")

# creando el bucle while

while dato != NUM :

   dato = int(input("Digita un numero: "))
   contador += 1

   if dato == NUM:
     print(f"Bien hecho, has encontrado el numero en {contador} intentos")

   elif dato > NUM:
     print("Mas bajo !!")

   else:
     print("Mas alto !!")
 
   


