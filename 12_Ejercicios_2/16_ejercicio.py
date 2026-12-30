# 16 Dada una lista de correos, usa un for y .endswith(".com") para contar cuántos terminan en .com.

# creando una lista

lista_correo = ['@Abc.com', '@daniel1104.com', '@dandancode', '@andreina', '1234@gkm.com']

# contador

contador = 0

# creando el for para recorrer la lista

for dato in lista_correo:

    if dato.endswith(".com") == True:
        contador += 1


print(contador)