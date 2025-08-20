persona = {"nombre":"Ivan","edad":22,"ciudad":"CDMX"}

print(persona["nombre"])
print(persona["edad"])
print(persona["ciudad"])

# Metodos 
"""
keys(): devuelve una vista de todas las claves del diccionario.
values(): devuelve una vista de todos los valores del diccionario.
items(): devuelve una vista de todos los pares clave-valor del diccionario.
update(otro_diccionario): actualiza el diccionario con los pares clave-valor de otro diccionario.
"""

print("----Metodos----")
print(persona.keys())
print(persona.values())
print(persona.items())
print(persona.update({"profesion":"Ingeniero"}))
print(persona)
