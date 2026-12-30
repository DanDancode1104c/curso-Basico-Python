cadena_1 = "hola soy daniel"
cadena_2 = "bienvenido MAQUINA"
cadena_3 = "hola"
cadena_4 = "12345"
cadena_5 = "cada,dia,es,mas,bonito,xd"

lista_prueba = ['D', 'a', 'n', 'i', 'e', 'l']

#Los metodos funcionan con la siguiente estructura
# dato.metodo(argumento)

# vamos a usar algunos metodos de cadena que son ampliamente utilizados en programacion

# Convierte a mayusculas (.upper)

mayus = cadena_1.upper()

#convierte a minusculas (.lower)

minus = cadena_2.lower()

#convierte la primera letra en mayuscula (.capitalize)

primera_letra_mayuscula = cadena_1.capitalize()

#con (.find ) buscamos una cadena en otra, si no encuentra coinsidencia devuelve -1

buscar_cadena_find = cadena_1.find("l")

#con (.index ) buscamos una cadena en otra pero esta nos devuelve una excepcion

buscar_cadena_index = cadena_1.index("a") #nos devuelve el valor de la posicion donde se encuentra la letra o el caracter

#con (.isnumeric) buscamos si en la cadena hay caracteres que sean numeros

es_numerico = cadena_4.isnumeric()

#con (.isalpha) buscamos si en la cadena hay caracteres que sean alfanumericos

es_alphanum = cadena_3.isalpha()

#con (.count ) buscamos cuantas veces se repite una letra o cuantas coincidencias hay entre 
#caracteres, si no hay aparece un 0

coincidencia = cadena_1.count("a")#la "a" aparece dos veces en la cadena

#con la FUNCION len(dato) podemos contar la cantidad de caracteres en una cadena

contar = len(cadena_1)#la cdena 1 tiene 15 caracteres contando los espacios

#con el metodo .starswith podemos ver si una cadena empiza con cierto valor

empiza_con = cadena_2.startswith("b")#si es cierto devuelve True

#con el metodo .endswith podemos ver si una cadena termina con cierto valor

termina_con = cadena_2.endswith("A")#devuelve True si es verdadera

#con el metodo ( .replace ) si se encuentra una coincidencia con el parametro que se le paso
#la cadena es reemplazada por otra que se le asigne

# la estructura es: variable = variable_1.replace("caracter_buscado","caracter_reemplazo")
cadena_nueva = cadena_2.replace("bienvenido","reemplazo")

#con el metodo .split convertimos la cadena en una lista segun el parametro que le pasemos
# en este caso cuando encuentre una , forma un nuevo dato
cadena_split = cadena_5.split(",")

# strip(): Este método elimina los espacios en blanco de más tanto al principio como al final de una cadena de texto o un caracter especial que querramos eliminar

#con el metodo .join() podemos pasar una lista a una cadena de caracteres, se pueden usar listas, tuplas, conjuntos(sets) y diccionarios siempre y cuando sean solo caracteres no numericos operables
cadena_6 = "".join(lista_prueba)
print(cadena_6)



# Puedes cambiar de cadena segun cada metodo aplicado
print(buscar_cadena_index)
print(cadena_split)
  