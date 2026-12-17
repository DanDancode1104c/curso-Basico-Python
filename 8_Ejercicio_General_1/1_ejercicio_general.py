
#promedio de duracion de los otros cursos 

otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4

#promedio del curso de dalto

curso_Dalto = 1.5

#promedio de relleno de otros cursos y el de Dalto

relleno_cursos = 5
relleno_Dalto = 3.5
 
#variables que muestran la diferencia entre porcentajes seccion A

diferencia_Dalto_min = 100 - (curso_Dalto / otros_cursos_min * 100)
diferencia_Dalto_max = 100 - curso_Dalto * 1000 // otros_cursos_max / 10 # se hace de esta manera para que los decimales queden cortos es la misma monda
diferencia_Dalto_promedio = 100 - (curso_Dalto / otros_cursos_promedio * 100)

#variables que muestran la diferencia entre el contenido basura B

diferencia_cursos_relleno = 100 - otros_cursos_promedio * 1000 // relleno_cursos / 10
diferencia_cursos_relleno_Dalto = 100 - curso_Dalto * 1000 // relleno_Dalto / 10

#variables que muestran a cuanto equivale ver 10 horas del curso de dalto en otros cursos 

equivalencia_Dalto_otros = otros_cursos_promedio * 100 // curso_Dalto / 10 # cuanto equivalen 10 horas de un curso de Dalto en otros cursos
equivalencia_otros_Dalto = curso_Dalto * 100 // otros_cursos_promedio / 10 # cuanto equivalen 10 horas de un curso cualquiera en un curso de Dalto

#mostrando en pantalla las diferencias porcentuales de la seccion A

print("---------------------------------------------")
print(f"El curso de Dalto tarda {diferencia_Dalto_min} % menos en explicar un mismo contenido que el curso promedio mas rapido")
print(f"El curso de Dalto tarda {diferencia_Dalto_max} % menos en explicar un mismo contenido que el curso promedio mas lento")
print(f"El curso de Dalto tarda {diferencia_Dalto_promedio} % menos en explicar un mismo contenido que el curso promedio")
print("---------------------------------------------")

#mostrando la diferencia porcentual del contenido basura seccion B


print("---------------------------------------------")
print(f"El contenido basura que se reduce con edicion en terminos de porcentajes es {diferencia_cursos_relleno} %")
print(f"El contenido basura que se reduce con edicion en terminos de porcentajes en un curso de Dalto es  {diferencia_cursos_relleno_Dalto} %")
print("---------------------------------------------")

#mostrando la equivalencia de las 10 horas en un curso de Dalto vs un curso cualquiera


print("---------------------------------------------")
print(f"Lo que equivale a ver 10 horas en un curso de dalto en otros cusos seria : {equivalencia_Dalto_otros} horas")
print(f"Lo que equivalen 10 horas en un curso cualquiera en el de Dalto seria de : {equivalencia_otros_Dalto} horas")
print("---------------------------------------------")
