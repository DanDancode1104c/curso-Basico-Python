#50.	Determina si una persona puede votar (debe ser mayor de 18 años y tener identi-ficación válida, pide ambos datos).
ci = 30000000
edad = int(input("Digite su edad: "))
ci_p = int(input("Digite su cedula de identidad: "))


if edad >= 18 and ci_p > ci:
    print("Usted es mayor de edad, puede votar")

else: 
    print("Usted no cumple con los requisitos para votar")