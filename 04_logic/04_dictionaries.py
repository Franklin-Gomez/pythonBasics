
## 04 - Dictionaries 
# Los dictionarios son colecciones de pares clave - valor. 
# sirven para almacenar datos relacionados.

# ejemplo de un diccionario 
from typing import TypedDict

class Sociales(TypedDict):
    x: str
    facebook: str


class Persona(TypedDict):
    nombre: str
    edad: int
    es_estudiante: bool
    calificaciones: list[int]
    sociales: Sociales

persona = { 
    "nombre" : "midudev",
    "edad" : 29,
    "es_estudiante" : True,
    "calificaciones" : [ 1,2,3], 
    "sociales" : {
        "x" : "diojproveera",
        "facebook" : "siuuu"
    }
}

# para acceder a los valores 
# print( persona["edad"]) # 29
# print( persona["sociales"]["facebook"] ) # siuu 
# print( persona["calificaciones"]) # [1,2,3]

# cambiar valores al acceder 
persona["edad"] = 10 
persona["calificaciones"][2] = 22 

# print( persona["edad"] ) # 10 
# print( persona["calificaciones"] ) # [ 1 , 2, 22 ]

# eliminar completamente una propiedad 
del persona["edad"]
# print(persona) # edad no Aparece 

# eliminar una propieda pero conservando su valor
calificaciones = persona.pop("calificaciones")
# print(calificaciones) # [1,2,33]
# print(persona) # nombre , es_estudiante , sociales || edad y calificaciones eliminados 

# sobreescribir un diccionario con otro diccionario 

a = { "name" : "midudev" , "age" : 10 }
b = { "name" : "jackson" , "age" : 22 }

a.update(b)

# print(a) # { name : jackson , age : 22 }
# print(b) # { name : jackson , age : 22 }


# comprobar si existe una propiedad 
print("name" in persona ) # False , por que esta key no existe en persona
print("nombre" in persona ) # True , por que si existe en persona 

# obtener todas las claves o keys
print(persona.keys()) # dict_keys(['nombre', 'es_estudiante', 'sociales'])

# obtener todos los valores o values 
print(persona.values()) # dict_values(['midudev', True, {'x': 'diojproveera', 'facebook': 'siuuu'}])

# obtener tanto clave como valor 
print(persona.items()) # dict_items([('nombre', 'midudev'), ('es_estudiante', True), ('sociales', {'x': 'diojproveera', 'facebook': 'siuuu'})])


for key, value in persona.items() : 
    print(f"{key} : {value}" )