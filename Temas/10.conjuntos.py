frutas = {"manzana","banana","naranja"}
numeros = set([1,2,3,4,5])

conjunto_1 = {1,2,3}
conjunto_2 = {3,4,5}

union = conjunto_1 | conjunto_2
print(union)

interseccion = conjunto_1 & conjunto_2
print(interseccion)

diferencia = conjunto_1 - conjunto_2
print(diferencia)

diferencia_simetrica = conjunto_1 ^ conjunto_2
print(diferencia_simetrica)


# Metodos en conjuntos

frutas.add("pera") # add(elemento): agrega un elemento al conjunto.
print(frutas)

frutas.remove("banana") # remove(elemento): elimina un elemento del conjunto. Si el elemento no existe, genera un error.
print(frutas)

frutas.discard("uva") # discard(elemento): elimina un elemento del conjunto si está presente. Si el elemento no existe, no hace nada.
print(frutas)

frutas.clear() # clear(): elimina todos los elementos del conjunto.
print(frutas)