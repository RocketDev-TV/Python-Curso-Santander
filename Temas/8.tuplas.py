# Tuplas
# A diferrencia de las listas, las tuplas no se pueden modificar una vez creadas (no se puede agregar, eliminar o cambiar elementos)
punto = (3,4)

print("Tupla")
print(punto[0])
print(punto[1])

# Metodos de tuplas
"""
count(elemento): devuelve el número de veces que aparece un elemento en la tupla. 
index(elemento): devuelve el índice de la primera aparición de un elemento en la tupla. Opcionalmente, se puede especificar el inicio y fin de la búsqueda. 
len(tupla): aunque no es un método de tupla propiamente dicho, esta función incorporada devuelve la longitud de la tupla.
"""

mi_tupla = (1,2,3,2,4,2)

print("Metodos")
print(mi_tupla.index(2))
"""
Busca el número 2 en la tupla desde el inicio.

El primer 2 está en el índice 1.
"""
print(mi_tupla.index(2,2))
"""
Aquí, .index(2, 2) indica:

Busca el número 2

A partir del índice 2 (inclusive)

Desde el índice 2: (3, 2, 4, 2) → el primer 2 aparece en el índice 3.
"""
print(mi_tupla.index(2,2,4))
"""
Aquí, .index(2, 2, 4) indica:

Busca el número 2

Desde el índice 2 hasta el índice 4 (exclusivo, o sea sin incluir el 4)

Subtupla evaluada: (3, 2) → el primer 2 está en índice 3.
"""