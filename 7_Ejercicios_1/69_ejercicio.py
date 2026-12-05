#Verifica si una URL ingresada comienza con https:// usando .startswith()

url = input("Digite su URL para determinar si el sitio es seguro o no: ")

url = url.startswith("https://")

if url == True:
    print("La pagina es segura, porque cumple con los protocolos de seguridad")

else: 
    print("La pagina no es segura, no posee los protocolos de seguridad")

    