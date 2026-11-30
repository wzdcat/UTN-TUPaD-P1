# EJERCICIO N°5 - "ESCAPE ROOM: LA ARENA DEL GLADIADOR"

print("=== BIENVENIDO A LA ARENA ===")
nombre = input("Nombre del gladiador: ").strip()
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del gladiador: ").strip()


vida_jugador = 100          
vida_enemigo = 100          
pociones = 3                
danio_pesado = 15           
danio_enemigo = 12          
turno_gladiador = True      

print("--- INICIO DEL COMBATE ---")

while vida_jugador > 0 and vida_enemigo > 0:
    turno_gladiador = True
    print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ").strip()
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        if not opcion.isdigit():
            print("Error: Ingrese un número válido.")
        else:
            print("Error: La opción debe ser 1, 2 o 3.")
        opcion = input("Opción: ").strip()
    opcion = int(opcion)

    if opcion == 1:
        danio = float(danio_pesado)
        if vida_enemigo < 20:
            danio = danio_pesado * 1.5          
            print("¡GOLPE CRÍTICO!")
        vida_enemigo = int(vida_enemigo - danio)
        print(f"¡Atacaste al enemigo por {danio:.1f} puntos de daño!")

    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for golpe in range(3):
            vida_enemigo -= 5
            print("   > Golpe conectado por 5 de daño")

    else:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print(">> ¡Te curaste 30 puntos de vida!")
        else:
            print("¡No quedan pociones!")

    if vida_enemigo > 0:
        turno_gladiador = False
        vida_jugador -= danio_enemigo
        print(f">> ¡El enemigo te atacó por {danio_enemigo} puntos de daño!")
        print("--- NUEVO TURNO ---")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")