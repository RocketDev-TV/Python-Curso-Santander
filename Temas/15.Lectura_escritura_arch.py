
# lectura ("r"), escritura("w"), anexar("a")

# Lectura de archivos

archivo = open("datos.txt","r")
contenido = archivo.read()
print(contenido)
archivo.close()

# Escritura de archivos

archivo = open("datos.txt","w")
archivo.write("Hola, mundo!.")
# Volvemos a abrir el archivo para leerlo cuando se modifica
with open("datps.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)
