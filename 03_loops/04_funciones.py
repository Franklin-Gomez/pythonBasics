##
# 04 - Funciones
# Bloques de codigo reutilizables y parametrizables que realizan una tarea especifica.
# Se definen con la palabra reservada def, seguida del nombre de la funcion y parentesis que pueden contener parametros.
# La funcion puede devolver un valor con la palabra reservada return.

""" Definicion de una funcion

def nombre_de_la_funcion(parametro1, parametro2 , ...):
    # docstring, puede ir 
    # cuerpo de la funcion
    return  valor_de_retorno # opcional

"""

# Ejemplo de una funcion para imprimir algo en consola 
def imprimir_mensaje():
    print("Hola, soy una funcion")

# imprimir_mensaje() # Llamada a la funcion

# Ejemplo de una funcion con parametro 
def saludar_a (nombre : str ) -> None: # La funcion no devuelve nada
    print(f"Hola {nombre}, soy una funcion con parametro")

#saludar_a("Juan") # Llamada a la funcion con parametro
#saludar_a("Maria") # Llamada a la funcion con parametro
#saludar_a("Pedro") # Llamada a la funcion con parametro

# el parametro es lo que acepta la funcion 
# el argument es lo que se le pasa a la funcion al momento de llamarla

# Funciones con mas parametros 
def sumar(a : int, b : int) -> int: # La funcion devuelve un valor
    return a + b

resultado = sumar(5, 3) # Llamada a la funcion con parametros

# print(f"El resultado de la suma es: {resultado}") # Imprime el resultado de la suma

# Documentar las funciones con docstring 

def restar(a : int  , b : int ) -> int:
    """ Esta funcion recibe dos numeros y devuelve la resta de ellos """
    return a - b
#print(restar.__doc__) # Imprime la documentacion de la funcion restar

#help( restar ) # Imprime la documentacion de la funcion restar

# Parametros por defecto en funciones 
def multiplicar( a : int , b : int = 2 ) -> int: # El parametro b tiene un valor por defecto
    """ Esta funcion recibe dos numeros y devuelve la multiplicacion de ellos """
    return a * b

# print(multiplicar(5)) # Llamada a la funcion con un parametro, el segundo parametro toma el valor por defecto


# Argumentos  por posicion y por clave o nombre
def describir_personas( nombre : str , edad : int , ciudad : str ) -> None:
    """ Esta funcion recibe el nombre, edad y ciudad de una persona y los imprime en consola """
    print(f"Nombre: {nombre}, Edad: {edad}, Ciudad: {ciudad}")

# describir_personas("barcelona" , "juancho" , 20) # argumentos por posicion


# describir_personas(edad = 20 , ciudad = "barcelona" , nombre = "juancho") # argumentos por clave o nombre , aqui no importa el orden de los argumentos 

# Argumentos *args y **kwargs 

# Argumentos de longitud de variable *args, pasar una cantidad variable de argumentos a una funcion, sin saber a cuantos argumentos se le pasaran a la funcion, se pasan como una tupla.
def sumar_todos(*args : int) -> int:
    """ Esta funcion recibe una cantidad variable de numeros y devuelve la suma de ellos """
    suma = 0; 
    for numero in args : 
        suma += numero
    return suma 


suma_total = sumar_todos(1, 2, 3, 4, 5) # Llamada a la funcion con una cantidad variable de argumentos


# Argumentos de clave-valor variable **kwargs

def mostrar_info(**kwargs :  str | int ) -> None:
    """ Esta funcion recibe una cantidad variable de argumentos de clave-valor y los imprime en consola """
    for clave, valor in kwargs.items():
        print(f"{clave} : {valor}") 

mostrar_info(nombre = "Juancho", edad = 20, ciudad = "Barcelona") # Llamada a la funcion con una cantidad variable de argumentos de clave-valor 
