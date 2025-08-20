# Try
print("----Try----")
try:
    # Codgio que puede generar una excepcion
    resultado = 10 / 0
    print(resultado)
except ZeroDivisionError:
    print("Error: Division por cero")

# Except
print("---Excep---")
try:
    # Codgio que puede generar una excepcion
    resultado = 10 / 0
    print(resultado)
except ZeroDivisionError:
    print("Error: Division por cero")
except ValueError:
    print("Valor invalido")

# Finally
print("---Finally---")
try:
    # Codigo que puede generar una excepcion
    archivo = open("archivo.txt","r")
except FileNotFoundError:
    print("Error: Archivo no encontrado")
finally:
    archivo.close() # Cerrer el archivo siempre, incliso si ocurre una excepcion
