#Integración: Crea un carrito de compras. Solicita producto y precio, guárdalos en un diccionario e imprime el resumen formateado con la primera letra en mayúscula.

#creando el carrito con un diccionario vacio
carrito = {}

#pidiendo al usuario que digite un producto
producto = input("Digite un producto que desee comprar: ")
precio = input("Digite el precio del producto que desea comprar: ")

#pasando a mayuscula la primera letra del producto
producto.capitalize()

#enviando el precio y el producto al carrito (diccionario)
carrito.update({producto : precio})

#imprimiendo el resumen 
print(carrito)