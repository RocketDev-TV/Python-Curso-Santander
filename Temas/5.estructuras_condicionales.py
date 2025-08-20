edad = 18

if edad >= 18:
    print("Tu edad es:",edad,"\nEres mayor de edad")

edad  = 15
if edad >= 18:
    print("Tu edad es:",edad,"\nEres mayor de edad")
else:
    print("Tu edad es:",edad,"\nEres menor de edad")


# elif
print("\n")
calificacion = 50

if calificacion >= 90:
    print("Buen promedio!.")
elif calificacion >= 80:
    print("Regular.")
elif calificacion >=60:
    print("Muy bajo.")
else:
    print("Necesitas mejorar.")

print("\n")
edad = 20

if edad < 18:
    print("Eres menor de edad.")

elif edad >= 18 and edad < 60:
    print("Eres un adulto.")
elif edad > 15:
    print("Mayor de 15 años.")
elif edad == 60:
    print("Feliz 60 cumple!!")
else:
    print("Eres adulto mayor.")