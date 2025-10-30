#pedimos al usuario que introduzca la cifra de las variables
#ke = 0.5 * mass * v**2
m = float(input("Introduzca la masa en kilogramos:"))
v = float(input("Introduzca la velocidad en m/s:"))

#calculamos con la formula
ke = 0.5 * m * v**2 #ke = energia cinetica

#hacemos que salga el resultado
print(f"La energía cinetica es de {ke} julios")



#otra forma mejorada: CONTROL DE ERRORES
try:
    masa = float(input("Introduzca la masa en kilogramos: "))
    velocidad = float(input("Introduzca la velocidad en m/s: "))
    
    ke = 0.5 * masa * velocidad**2
    print(f"La energía cinética es de {ke:.2f} J")
except ValueError:
    print("Por favor, introduzca un número válido.")
