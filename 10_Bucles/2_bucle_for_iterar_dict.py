#creando un diccionario para luego iterarlo

diccionario = {

'nombre' : "Daniel",
'apellido' : "Carrasquel",
'edad' : 24

}

print("-----------------------------------------------------------------")

#para iterar un diccionario usamos el metodo .items que ya habiamos trabajado anteriormente

for datos in diccionario.items():
    key = datos[0]#llave
    value = datos[1]#valor
    print(f'la clave es: {key} y su valor es: {value}')

print("-----------------------------------------------------------------")
