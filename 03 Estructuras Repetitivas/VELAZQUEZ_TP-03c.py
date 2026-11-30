#EJERCICIO N°3 - AGENDA DE TURNOS CON NOMBRES


operador = input("Nombre del operador: ")
while not operador.isalpha():
    print("Error: El nombre debe contener solo letras.")
    operador = input("Ingrese nuevamente el nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

cerrar_sistema = False
while not cerrar_sistema:
    print("\n--- Menú de opciones ---")
    print("1. Reservar turno")
    print("2. Cancelar turno (por nombre)")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Error: Opción inválida. Ingrese un número del 1 al 5.")
        opcion = input("Opción: ")
        
    opcion_int = int(opcion)
    
    if opcion_int == 5:
        print(f"Cerrando sistema. Hasta luego {operador}!")
        cerrar_sistema = True
        
    elif opcion_int == 1:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (int(dia) != 1 and int(dia) != 2):
            print("Error: Ingrese una opción válida (1 para Lunes o 2 para Martes).")
            dia = input("Ingrese su opción: ")
        dia_int = int(dia)
        
        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            print("Error: El nombre debe contener solo letras.")  
            paciente = input("Ingrese nuevamente el nombre del paciente: ")
            
        if dia_int == 1:
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: El paciente ya tiene un turno reservado para el lunes.")
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado con éxito en el turno 1 del lunes.")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado con éxito en el turno 2 del lunes.")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado con éxito en el turno 3 del lunes.")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado con éxito en el turno 4 del lunes.")
            else:
                print("Lo sentimos, no hay turnos disponibles para el lunes.")
                
        elif dia_int == 2:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: El paciente ya tiene un turno reservado para el martes.")
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado con éxito en el turno 1 del martes.")
            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado con éxito en el turno 2 del martes.")
            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado con éxito en el turno 3 del martes.")
            else:
                print("Lo sentimos, no hay turnos disponibles para el martes.")

    elif opcion_int == 2:
        dia = input("Elegir día para cancelar (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (int(dia) != 1 and int(dia) != 2):
            print("Error: Ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día para cancelar (1=Lunes, 2=Martes): ")
        dia_int = int(dia)
        
        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha():
            print("Error: El nombre debe contener solo letras.")
            paciente = input("Nombre del paciente a cancelar: ")
            
        encontrado = False
        if dia_int == 1:
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True
        elif dia_int == 2:
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True
                
        if encontrado:
            print(f"El turno de {paciente} ha sido cancelado.")
        else:
            print(f"No se encontró registro de ningún paciente con el nombre {paciente} en ese día.")

    elif opcion_int == 3:
        dia = input("Elegir día para ver agenda (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (int(dia) != 1 and int(dia) != 2):
            print("Error: Ingrese 1 o 2.")
            dia = input("Elegir día para ver agenda (1=Lunes, 2=Martes): ")
        dia_int = int(dia)
        
        if dia_int == 1:
            print("\n--- Agenda Lunes ---")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia_int == 2:
            print("\n--- Agenda Martes ---")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion_int == 4:
        lunes_ocupados = 0
        if lunes1 != "": lunes_ocupados += 1
        if lunes2 != "": lunes_ocupados += 1
        if lunes3 != "": lunes_ocupados += 1
        if lunes4 != "": lunes_ocupados += 1
        lunes_disponibles = 4 - lunes_ocupados
        
        martes_ocupados = 0
        if martes1 != "": martes_ocupados += 1
        if martes2 != "": martes_ocupados += 1
        if martes3 != "": martes_ocupados += 1
        martes_disponibles = 3 - martes_ocupados
        
        print("\n--- Resumen General ---")
        print(f"Lunes - Ocupados: {lunes_ocupados} | Disponibles: {lunes_disponibles}")
        print(f"Martes - Ocupados: {martes_ocupados} | Disponibles: {martes_disponibles}")
        
        if lunes_ocupados > martes_ocupados:
            print("Día con más turnos: Lunes")
        elif martes_ocupados > lunes_ocupados:
            print("Día con más turnos: Martes")
        else:
            print("Día con más turnos: Empate entre Lunes y Martes")
