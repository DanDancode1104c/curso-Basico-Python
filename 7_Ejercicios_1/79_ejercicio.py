#Pide una frase y reemplaza un texto específico ingresado por el usuario por otro de su elección.

frase = input("Digite una frase: ")

texto = input("Digite que texto quiere reemplazar en su frase anterior: ")

reemplazo = input("Digite el texto a reemplazar: ")

frase = frase.replace(texto,reemplazo)# usando el metodo replace para reemplazar una cadena en la posicion de otra

print("Su frase modificada es: ",frase)
