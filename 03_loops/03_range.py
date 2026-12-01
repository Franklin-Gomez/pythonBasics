###
# 03 - range()
# Permite crear una secuencia de números, que puede ser utilizada en un bucle for.
# range(inicio, fin, paso)
###


print("\nrange():")

# Crear un rango/secuencia de números del 1 al 10 pero lo crea bajo demanda es decir no es una lista, es un objeto range que genera los números cuando se necesitan.
# nums = range(1, 11) #  NO ES UNA LISTA 

# for num in nums : # o podria ser ---- for num in range(1, 11) :
#     print(num)

# range( inicio , fin )
# for num in range(1, 11): # 1 al 10
#     print(num)

# range( inicio , fin , paso )
# for num in range(1, 11, 2): # 1 al 10 de 2 en 2
#     print(num)

# numeros negativos 
# for num in range( -5 , 0 ) : 
#     print(num)

# lista descendente de 10 a 1
# for num in range( 10 , 0 , -1 ) :
#     print(num)

# crear una lista a partir de un rango
# lista = list(range(1, 11)) # 1 al 10
# print(lista)

# range para hacer lo mismo 5 veces
# for _ in range(5): # 0 al 4 ---- el _ es una convención para indicar que no se va a usar la variable
#     print("Hola Mundo x5")