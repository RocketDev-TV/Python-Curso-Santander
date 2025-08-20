def funcion():
    condicion = True
    if condicion:
        raise Exception("Descripcion del error")

try:
    funcion()
except Exception as e:
    print(f"Error: {str(e)}")