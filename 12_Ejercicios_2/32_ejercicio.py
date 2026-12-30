# 32 Crea una función normalizar_nombres(lista_nombres) que limpie espacios, aplique .title() a cada nombre y retorne la lista ordenada alfabéticamente con .sort().

lista = [" daniel ",  " eduardo ",  " andreina "]

def normalizar_nombres(lista_nombres):

  datos_limpios = [dato.strip().title() for dato in lista_nombres] # asi se aplican los metodos en una lista de str (dato.metodo for dato in lista[datos])
  datos_limpios.sort()

  return datos_limpios


data = normalizar_nombres(lista)
print(data)