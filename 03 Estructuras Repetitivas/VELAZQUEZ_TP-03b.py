# EJERCICIO N°2 — "ACCESO AL CAMPUS Y MENÚ SEGURO"

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 1
max_intentos = 3
acceso_concedido = False

while intentos <= max_intentos and not acceso_concedido:
    print(f"Intento {intentos}/{max_intentos}")
    usuario = input("Usuario: ")
    clave = input("Clave: ")
    
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso_concedido = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.\n")
        intentos += 1

if not acceso_concedido:
    print("Cuenta bloqueada")
else:
    salir = False
    while not salir:
        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")    
        opcion = input("Opción: ")
        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        else:
            opcion_int = int(opcion)
            
            if opcion_int == 1:
                print("Inscripto")
                
            elif opcion_int == 2:
                nueva_clave = input("Nueva clave: ")
                
                if len(nueva_clave) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirmacion = input("Confirme nueva clave: ")
                    if nueva_clave == confirmacion:
                        clave_correcta = nueva_clave
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
                        
            elif opcion_int == 3:
                print("Tu dedicación de hoy puede convertirse en la oportunidad de mañana.")
                
            elif opcion_int == 4:
                print("Saliendo...")
                salir = True
