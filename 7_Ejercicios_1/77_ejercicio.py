#Pide un texto e indica si está compuesto únicamente por caracteres alfanuméricos (.isalnum())
#isalnum solo da True si y solo si hay caracteres alfanumericos (a - z) o (A - Z) / (1 2 3 4 5 6 7 8 9 0)

texto = input("Digite un texto: ")

alfa_num = texto.isalnum()

if alfa_num == True: 
    print("El texto que usted ha digitado es completamente alfanumerico")

else:
    print("El texto que usted ha digitado no es completamente alfanumerico o contiene caracteres que no son alfanumericos")