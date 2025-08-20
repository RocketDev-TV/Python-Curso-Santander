# Entrada y salida de datos

nombre = input("Ingresa tu nombre:")
edad = input("Ingresa tu edad:")

print(f"Hola,{nombre}!")
print(f"Tiebes {edad} años")

"""
IMPORTANTE
La función input() siempre devuelve una cadena de texto.
Si deseas trabajar con otros tipos de datos, como números 
enteros o flotantes, debes realizar una conversión explícita 
utilizando funciones como int() o float().
"""

peso = int(input("Ingresa tu peso en KG: "))

if peso <= 70:
    print(f"Tu peso es de {peso} KG, estas bien")
else: 
    print("Bajale a los tamales pa.")