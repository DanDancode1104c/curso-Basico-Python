#36.	Pide un número al usuario e imprime True si está en el rango entre 10 y 50

num = float(input("Digite un número: "))

num = num >= 10 and num <= 50 # si el numero esta en el rango de 10 y 50 saldra True, si no False sin necesidad de un condicional

print(num)