# Listas

frutas = ["manzana", "banana", "naranja"]

print("++Ascendente")
print(frutas[0])
print(frutas[1])
print(frutas[2])

print("--Descendente")
print(frutas[-1])
print(frutas[-2])
print(frutas[-3])

# Metodos
"""
append(elemento): agrega un elemento al final de la lista.
insert(indice, elemento): inserta un elemento en una posición específica de la lista.
remove(elemento): elimina la primera aparición de un elemento en la lista.
pop(indice): elimina y devuelve el elemento en una posición específica de la lista.
sort(): ordena los elementos de la lista en orden ascendente.
reverse(): invierte el orden de los elementos en la lista.
"""
print("\n[+]---Metodos---[+]")
print("Appen.") # append(elemento): agrega un elemento al final de la lista.
frutas.append("pera")
print(frutas)

print("Insert.") # insert(indice, elemento): inserta un elemento en una posición específica de la lista.
frutas.insert(1,"uva")
print(frutas)

print("Remove.") # remove(elemento): elimina la primera aparición de un elemento en la lista.
frutas.remove("banana")
print(frutas)

print("Pop.") # pop(indice): elimina y devuelve el elemento en una posición específica de la lista.
fruta_eliminada = frutas.pop(2)
print(frutas)
print("Fruta eliminada:", fruta_eliminada)

print("Sort.") # sort(): ordena los elementos de la lista en orden ascendente.
frutas.sort()
print(frutas)

print("Reverse.") # reverse(): invierte el orden de los elementos en la lista.
frutas.reverse()
print(frutas)

# Listas de comprension

numeros = [1,2,3,4,5]
cuadrados = [x ** 2 for x in numeros if x % 2 == 0]
print(cuadrados)