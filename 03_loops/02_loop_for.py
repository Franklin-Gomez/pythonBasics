# 02 - Bucles ( for )
# Permiten ejecutar un bloque de codigo repetidamente mientras ITERA  un iterable o una lista 


# Iterar una lista 
frutas = ["manzana" , "pera" , "mandarina"]
for fruta in frutas :  # iterara dependiendo de la cantidad de elementos 
    print(  fruta )

# Iterar sobre cualquier cosa que sea iterable 
cadena = "midudev"
for caracter in cadena : 
    print( caracter )

# recuperar el indice 
# enumerate(), get propiedades de esta lista 
frutas = ["manzana" , "pera" , "mandarina"]

 # el orden es importante, index primero y luego valor , los nombre son opcionales 
for index, fruta in enumerate( frutas ) :
    print(f"El indice es {index} y la fruta es {fruta}")

# bucles anidados , uno dentro de otro. 

letras = ["a" , "b" , "c"]
numeros = [ 1, 2, 3]

for letra in letras : 
    for numero in numeros :
        print(f"{letra} x { numero } = { letra * numero}")

# break
animales = ["perro" ,"gato" ,"raton" , "loro" , "pez" ,"canario"]

for index, animal in enumerate(animales) : 
    
    print( animal )

    if animal == "loro":
        print(f"El loro esta escondido en la posicion {index}")
        break

#continue 
for index, animal in enumerate(animales) : 
    
    if animal == "loro": 
        continue # no llega al print(animal) sino que cortamos aqui y que siga el sig iteracion

    print( animal )

# comprension de listas ( list comprenhension )
animales = ["perro" ,"gato" ,"raton" , "loro" , "pez" ,"canario"]
animales_mayos = [ animal.upper() for animal in animales ] # todos los caracteres a mayuscula , hacer el for en una sola linea 

# muestra los numeros pares de una lista 
pares = [num for num in [ 1,2,3,4, 5,6] if num % 2 == 0 ]
print( pares )