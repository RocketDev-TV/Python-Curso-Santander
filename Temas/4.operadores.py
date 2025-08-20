"""""
[+]----Aritmeticos----[+]
Suma (+): suma dos valores.
Resta (-): resta el segundo valor del primero.
Multiplicación (*): multiplica dos valores.
División (/): divide el primer valor por el segundo y devuelve un resultado de tipo flotante.
División entera (//): divide el primer valor por el segundo y devuelve un resultado de tipo entero (se descarta la parte decimal).
Módulo (%): devuelve el resto de la división entre el primer valor y el segundo.
Exponenciación (**): eleva el primer valor a la potencia del segundo.
"""""

a = 10
b = 3

suma = a + b
resta = a - b
multiplicacion = a * b
division = a / b
modulo = a % b
exponenciacion = a ** b

print("----Aritmeticos----")
print("Suma de",a,"+",b,":",suma)
print("Resta de",a,"-",b,":",resta)
print("Multiplicaion de",a,"*",b,":",multiplicacion)
print("Division de",a,"/",b,":",division)
print("Modulo de",a,"%",b,":",modulo)
print("Exponenciacion de",a,"^",b,":",exponenciacion)

"""""
[+]----De comparacion----[+]
Igual a (==): devuelve True si ambos valores son iguales.
Diferente de (!=): devuelve True si los valores son diferentes.
Mayor que (>): devuelve True si el primer valor es mayor que el segundo.
Menor que (<): devuelve True si el primer valor es menor que el segundo.
Mayor o igual que (>=): devuelve True si el primer valor es mayor o igual que el segundo.
Menor o igual que (<=): devuelve True si el primer valor es menor o igual que el segundo.
"""""

a = 20
b = 6

igual = a == b      # Falso
diferente = a != b  # Verdadero
mayor_que = a > b   # Verdadero
menor_que = a < b   # Falso
ma_igual = a >= b   # Verdadero
me_igual = a <= b   # Falso

print("----De comparacion----")
print(a,"==",b,":",igual)
print(a,"!=",b,":",diferente)
print(a,">",b,":",mayor_que)
print(a,"<",b,":",menor_que)
print(a,">=",b,":",ma_igual)
print(a,"<=",b,":",me_igual)
a = 6
b = 20
me_igual = a <= b   # Verdadero
print(a,"<=",b,":",me_igual)

"""""
[+]----Logicos----[+]
AND (and): devuelve True si ambas condiciones son verdaderas.
OR (or): devuelve True si al menos una de las condiciones es verdadera.
NOT (not): invierte el valor de una condición, devuelve True si la condición es falsa y False si la condición es verdadera.
"""""

a = 10
b = 3

res_and = (a > 5) and (b < 5)   # Verdadero
res_or = (a > 15) or (b < 5)    # Verdadero
res_not = not (a > 5)          # Falso

print("----Logicos----")
print(a," > 5 and ",b," < 5:", res_and)
print(a," > 15 or ",b," < 5:", res_or)
print("not ",a," > 5:", res_not)
