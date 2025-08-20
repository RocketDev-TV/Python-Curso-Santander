# for
"""
for variable in secuencia:
    # Bloque de código a repetir
    instrucciones
"""

frutas  = ["manzana", "banana", "naranja"]

for fruta in frutas:
    print(fruta)

# while
"""
while condicion:
    # Bloque de código a repetir
    instrucciones
"""

contador = 0

while contador < 5:
    print(contador)
    contador += 1

print("\nMultiplos de 2 de con bucle for:")
for numero in range(1,6):
    print(numero * 2)

contador  = 0

# Control de bucles
# Break
print("\nBreak")
while True:
    print(contador)
    contador += 1

    if contador == 5:
        break

# Continue
print("\nContinue")
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

usuarios = ["Ivan", "   ", "", "Carlos", "  Pedro  ", None, "Luis"]

print("\nUsuarios válidos:")
for usuario in usuarios:
    if not usuario or usuario.strip() == "":
        continue  # Saltamos si el nombre está vacío o son solo espacios
    
    print(usuario.strip())  # Imprimimos el nombre limpio

# Pass
for i in range(5):
    pass
