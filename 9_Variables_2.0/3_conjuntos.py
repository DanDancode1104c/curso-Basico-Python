#creando un conjunto 

conjunto = set(["dato1","dato2"])

#metiendo un conjunto en otro con frozenset

conjunto1 = frozenset(["dato1","dato2"])
conjunto2 = {conjunto1, "dato3"}

#Teoria de conjuntos

conjunto1 = {1,3,5,7}
conjunto2 = {1,3,7}

#el resultado que devuelve el metodo .issubset es True o False

#verificando si es un subconjunto
resultado_sub  = conjunto2.issubset(conjunto1)
resultado_sub = conjunto2 <= conjunto1 #otra forma de comparar si es un subconjunto, tambien devuelve True

#el resultado que devuelve el metodo .issuperset es True o False

#verificando si es un superconjunto
resultado_sup  = conjunto1.issuperset(conjunto2)
resultado_sup = conjunto1 >= conjunto2 #otra forma de comparar si es un superconjunto, tambien devuelve True

#verifiando si hay alguna coinsidencia con el metodo .isdisjoint

resultado_dis = conjunto1.isdisjoint(conjunto2) #Es falso porque conservan aunque sea un dato igual en ambos conjuntos

print(resultado_dis)


