# Pide al usuario que introduzca un año y determina si es bisiesto.
# Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.

# input_anio = int(input("Introduce un año: ")) # Pide al usuario que introduzca un año

# def es_bisiesto(anio : int) -> bool:
#     """ Esta funcion recibe un año y devuelve True si es bisiesto y False si no lo es """
#     if anio % 4 == 0:
#         if anio % 100 == 0:
#             if anio % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return True
#     else:
#         return False

# bisiesto = es_bisiesto(input_anio) # Llamada a la funcion con el año introducido por el usuario

# print(f"El año {input_anio} {'es' if bisiesto else 'no es'} bisiesto") # Imprime si el año es bisiesto o no


# ------------------------------ Ejercicio 2 ------------------------------

# Pide al usuario que introduzca una edad y la clasifique en:
# - Bebé (0-2 años)
# - Niño (3-12 años)
# - Adolescente (13-17 años)
# - Adulto (18-64 años)
# - Adulto mayor (65 años o más)

# input_edad = int(input("Ingrese la edad : "))

# def categoria_clasificacion( input_edad : int  ) -> str :
#     if input_edad >= 0 and input_edad <= 2  : 
#         return "bebe" 

#     if input_edad >= 3 and input_edad <= 12  : 
#         return "Niño"

#     if input_edad >= 13 and input_edad <= 17  : 
#         return "Adolescente" 

#     if input_edad >= 18 and input_edad <= 64  : 
#         return "Adulto"  

#     return "Adulto Mayor"

# categoria_edad = categoria_clasificacion( input_edad )

# print( categoria_edad )

# ---------------------------- Ejercicio 3 -----------------------------------

# Pide al usuario que introduzca un número entero positivo.
# Calcula su factorial usando un bucle while.
# El factorial de un número entero positivo es el producto de todos los números del 1 al ese número. Por ejemplo, el factorial de 5
# 5! = 5 x 4 x 3 x 2 x 1 = 120.

# referencia = int( input ("Ingrese un numero : "))

# def factorial( referencia : int  ) -> int :
#     i : int = 1
#     contador = 1
    
#     while i <= referencia : 
#         contador *= i
#         i += 1

#     return contador

# factoria_es = factorial( referencia )

# print(f"El factorial es { factoria_es }")

# ----------------------- Ejercicio 4 -----------------------------------------------
# Pide al usuario que introduzca un número entero positivo N.
# Imprime todos los números primos menores o iguales que N usando un bucle while.

# numero = int(input("Ingrese el numero : "))

# def numero_primo(numero : int ) : 

#     candidato_numero_primo = 2
#     numero_primo : list[int] = []
    
#     while  candidato_numero_primo <= numero : 

#         i = 1
#         contador_divisores = 0
        
#         while i <= candidato_numero_primo : 
#             if  candidato_numero_primo % i == 0 :
#                 contador_divisores += 1
#             i += 1

#         if contador_divisores == 2 : 
#             numero_primo.append(candidato_numero_primo)

#         candidato_numero_primo += 1
    
#     return numero_primo


# resultado = numero_primo( numero )

# print( resultado )
    

# ------------------------------ Ejercicio 5 ------------------------------------------------
# Calcular la media de una lista
# Dada la siguiente lista de números:
# numeros = [10, 20, 30, 40, 50]
# Calcula la media de los números usando un bucle for.

# numeros = [ 1,2 ]


# def calcu_media ( numeros : list[int] ) -> int :

#     contador : int = 0

#     for numero in numeros :         
#         contador  += numero

#     media = int(contador / len(numeros)) 

#     return media 
    

# media = calcu_media( numeros )

# print( media )