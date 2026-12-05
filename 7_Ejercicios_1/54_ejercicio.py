#Solicita el lado de un triángulo e indica si es Equilátero, Isósceles o Escaleno


l1 = float(input("Digite la magnitud del lado 1: "))
l2 = float(input("Digite la magnitud del lado 2: "))
l3 = float(input("Digite la magnitud del lado 3: "))

if l1 == l2 and l2 == l3:
    print("El triangulo es un triangulo Equilatero")

elif l1 == l2 and l2 != l3:
    print("El triangulo es un triangulo Isosceles")

else:
    print("El triangulo es un triangulo Escaleno") 