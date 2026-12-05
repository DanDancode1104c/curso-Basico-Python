#39.	Solicita el peso (kg) y la altura (m) del usuario y calcula su IMC 

print("Bienvenido a la calculadora del indice de masa corporal: ")

masa = float(input("Digite su peso en kg: "))
altura = float(input("Digite su altura en metros (m): "))

imc = (masa)/(altura ** 2)# con el ** indicamos exponente 

print("Su indice de masa corporal es : ",imc," kg/m^2")

