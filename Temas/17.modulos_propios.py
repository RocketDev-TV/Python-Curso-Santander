import mi_modulo

mi_modulo.saludo("Ivan")
res = mi_modulo.calcular_suma(5,2)
print(res)

import operaciones
import utilidades

res1 = operaciones.suma(5,3)
res2 = operaciones.resta(10,5)

utilidades.imp_mensaje(f"El resultado de la suma es:{res1}")
utilidades.imp_mensaje(f"El resultado de la sresta es:{res2}")
nombre = utilidades.obtener_nm_usuario()
print(f"El usuario es: {nombre}")

