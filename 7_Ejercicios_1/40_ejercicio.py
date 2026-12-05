#40.	Solicita una palabra y un entero N, e imprime la palabra repetida N veces

palabra = input("Digite una palabra o frase: ")
num = int(input("Digite un número entero: "))



print(f"{palabra}\n" * num)# cuando usamos f"{variable}\n" se imprime un salto de linea solo si hacemos la multiplicacion dentro del parentesis"
