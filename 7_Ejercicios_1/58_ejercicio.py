#Pide la temperatura actual: si es menor a 15 °C sugiere abrigo, si está entre 15 °C y 28 °C ambiente agradable, si es mayor a 28 °C sugiere usar ventilador.

#bienvenida
print("####### Termometro Digital #######")

#inicializando y pidiendo la temperatura al usuario
#decidi usar float debido a que la temperatura puede ser un numero decimal

temperatura = float(input("Digite una temperatura en grados celsius: "))

if temperatura < 15:
    print("La temperatura es baja, sugiero que utilice abrigo.")

elif temperatura >= 15 and temperatura <= 28:
    print("La temperatura es agradable, puedes relajarte.")

else:
    print("La temperatura es alta debe usar ventilador o aire.")

    