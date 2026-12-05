#49.	Pide la hora actual (0 a 23) e imprime "Buenos días", "Buenas tardes" o "Buenas noches"

hora = int(input("Digite la hora actual de las 0 a las 23 horas: "))

if hora < 0 or hora > 23:
    print("Debe colocar una hora entre las 0 y 23")

elif hora >= 0 and hora < 12: 
    print("Buenos dias")

elif hora >= 12 and hora < 18: 
    print("Buenas tardes")

else: 
    print("Buenas noches")