# 34 Crea una función validar_password(clave) que retorne True si tiene al menos 8 caracteres, contiene al menos un dígito y no tiene espacios. 

def validar_password(clave : str): # le indica al programa que se espera un string

    espacio_vacio = False # Declarando la bandera 
    contraseña = [] # Declarando la lista 
    contador = 0 # Declarando el contador

  
    for dato in clave:
       
        contraseña.append(dato) # pasando cada digito del string a una lista
        
        if str(dato).isdigit(): # si el dato es un digito, el contador aumenta NOTA (el hint str indica al editor que se espera un dato tipo str)
            contador += 1 
        
        elif dato == " ": # si el dato es un espacio vacio la variable cambia a True (verdadero)
            espacio_vacio = True

    
    tamaño = len(contraseña) # contando cuantos caracteres tiene la contraseña
    
    if tamaño >= 8 and espacio_vacio == False and contador != 0: # si se cumplen las 3 condiciones retorna True si no retorna False
        return True
    
    else:
        return False

    
    



contraseña = input("Digite una contraseña: ")

dato = validar_password(contraseña)
print(dato)

     
