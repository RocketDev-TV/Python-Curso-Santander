def saludo():
    print("Hola, soy una funcion!")
# Llamamos a la funcion
saludo()

# Parametros y argumentos
print("----Parametros y argumentos----")
def saludo_2(nombre):
    print(f"Hola, {nombre}!")

saludo_2("Ivan")

# Valor de retorno
print("----Valor de retorno----")
def suma(a,b):
    return a + b

a = 3
b = 4
res = suma(a,b)

print(f"El resultado de la suma de {a} + {b} es {res}")


# Funciones anonimas
print("----Lambda----")
cuadrado = lambda x: x ** 2
print(cuadrado(5))

# Alcance de las variables (local vs global)
print("----Local vs Global----")
def funcion():
    variable_local = 10
    print(variable_local)

variable_global = 10

def funcion_2():
    print(variable_global)

print("Var local:")
funcion()
print("Var global:")
funcion_2()
print(variable_global)
#print(variable_local)

# Documentacion de funciones (docstrings)
def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.

    Args:
        base (float): La base del rectángulo.
        altura (float): La altura del rectángulo.

    Returns:
        float: El área del rectángulo.
    """
    return base * altura

# Funciones con numero vairbale de argumentos
print("----# de Argumentos variables----")
def suma_var(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total

print(suma_var(5,4,6))
print(suma_var(9,4,5,6,3))