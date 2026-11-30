# EJERCICIO N°4 - ESCAPE ROOM: LA BOVEDA"


energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

forzar_seguidas = 0

nombre_agente = input("Nombre del agente: ")
while not nombre_agente.isalpha():
    print("Error: El nombre debe contener solo letras.")
    nombre_agente = input("Nombre del agente: ")

print(f"\n¡Bienvenido Agente {nombre_agente}! Tu misión empieza ahora.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    print("\n----------------------------")
    print(f"ESTADO - Energía: {energia} | Tiempo: {tiempo}h | Cerraduras Abiertas: {cerraduras_abiertas}/3")
    print(f"Progreso Código Hackeo: '{codigo_parcial}' (Largo: {len(codigo_parcial)})")
    print("------------------------------")
    
    print("1. Forzar cerradura (Costo: -20 energía, -2 tiempo)")
    print("2. Hackear panel (Costo: -10 energía, -3 tiempo)")
    print("3. Descansar (Costo: +15 energía, -1 tiempo)")
    
    opcion = input("Elija su acción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: Ingrese un número válido entre 1 y 3.")
        opcion = input("Elija su acción: ")
        
    opcion_int = int(opcion)
    
    if opcion_int == 1:
        forzar_seguidas += 1
        
        energia -= 20
        tiempo -= 2
        
        if forzar_seguidas == 3:
            alarma = True
            print("¡La cerradura se trabó! Se ha activado la alarma automáticamente.")
        else:

            if (energia + 20) < 40:
                print("¡ALERTA! Tu energía es baja. Hay riesgo de activar la alarma.")
                riesgo = input("Elija un número del 1 al 3: ")
                while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                    print("Error: Debe ser un número del 1 al 3.")
                    riesgo = input("Elija un número del 1 al 3: ")
                
                if int(riesgo) == 3:
                    alarma = True
                    print("¡Mala suerte! Activaste la alarma por falta de precisión.")
            
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Éxito! Lograste forzar y abrir 1 cerradura.")

    elif opcion_int == 2:
        forzar_seguidas = 0  
        
        energia -= 10
        tiempo -= 3
        
        print("Iniciando hackeo de panel...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Progreso paso {paso}/4: Cargando bit... Código parcial actual: {codigo_parcial}")
            
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("¡Hackeo completado con éxito! Se abrió automáticamente 1 cerradura.")
            else:
                print("El código es válido, pero todas las cerraduras ya están abiertas.")

    elif opcion_int == 3:
        forzar_seguidas = 0  
        
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100
            
        print("Te tomas un momento para recuperar el aliento (+15 energía).")
        
        if alarma:
            energia -= 10
            print("El estrés de la alarma encendida te drena -10 de energía extra.")


print("\n--- FIN DE LA PARTIDA ---")

if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
    print(f"DERROTA (Bloqueo): La alarma estaba encendida y se te agotó el tiempo de reacción. El sistema se bloqueó.")
elif cerraduras_abiertas >= 3:
    print(f"¡VICTORIA! El Agente {nombre_agente} abrió las 3 cerraduras y logró ingresar a la bóveda.")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energía y te desmayaste antes de abrir la bóveda.")
elif tiempo <= 0:
    print("DERROTA: Se te acabó el tiempo límite y los guardias te atraparon.")
elif alarma:
    print("DERROTA: La alarma se activó y tuviste que huir con las manos vacías.")
