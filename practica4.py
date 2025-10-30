#calculamos el movimiento de un objeto según el uinput del usuario
# movimiento rectilineo uniformemente acelerado
#pedimos cifras de las variables
#v = vinicial + at , x = xinicial + vinicial*t + 0.5*a*t**2
#Para que el programa no se detenga ante un error, empleamos try/except
try:
    v_inicial = float(input("Introduzca la velocidad inicial en metros por segundos:"))
    t = float(input("Introduzca el tiempo en segundos:"))
    x_inicial = float(input("Introduzca la posición inicial en metros:"))
    a = float(input("Introduzca la aceleración em metros por segundo**2:"))
    #fórmula 1
    v = v_inicial + a * t #m/s
    #formula 2
    x = x_inicial + v_inicial* t + 0.5 * a * t**2 #m
    print(f"La velocidad es de {v}m/s")
    print(f"La posición es de {x} m")
except ValueError:
    print("Introduzca un número válido")


