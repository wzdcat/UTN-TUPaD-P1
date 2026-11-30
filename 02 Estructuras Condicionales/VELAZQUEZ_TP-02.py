#TRABAJO PRÁCTICO - ESTRUCTURAS CONDICIONALES

#ACTIVIDAD N°1
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Usted es mayor de edad.")


#ACTIVIDAD N°2
nota_usuario = float(input("Ingrese su nota: "))
if nota_usuario >= 6:
    print("Aprobado.")
else:
    print("Desaprobado.")


#ACTIVIDAD N°3
numero_par = int(input("Ingrese un número par: "))
if numero_par % 2 == 0:
    print("Ha ingresado un número par.")
else:
    print("Por favor, ingrese un número par.")


#ACTIVIDAD N°4
categoria_edad = int(input("Ingrese su edad: "))
if categoria_edad >= 0 and categoria_edad < 12:
    print("Usted es un niño.")    
elif categoria_edad >= 12 and categoria_edad < 18:
    print("Usted es un adolescente.")
elif categoria_edad >= 18 and categoria_edad < 30:
    print("Usted es un adulto joven.")
elif categoria_edad >= 30:
    print("Usted es un adulto.")


#ACTIVIDAD N°5
contraseña = input("Ingrese una contraseña: ")
if len(contraseña) >= 8 and len(contraseña) <= 14:
    print("Ha ingresado una contraseña correcta.")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres.")


#ACTIVIDAD N°6
consumo_mensual = int(input("Ingrese su consumo mensual de energía en kWh: "))
if consumo_mensual < 150:
    print("Consumo bajo.")
elif consumo_mensual >= 150 and consumo_mensual <= 300:
    print("Consumo medio.")
elif consumo_mensual > 300 and consumo_mensual <= 500:
    print("Consumo alto.")
elif consumo_mensual > 500:
    print("Considere medidas de ahorro energético.")



#ACTIVIDAD N°7
palabra_o_frase = input("Ingrese una palabra o frase: ")
if palabra_o_frase [-1] == "a" or palabra_o_frase [-1] == "e" or palabra_o_frase [-1] == "i" or palabra_o_frase [-1] == "o" or palabra_o_frase [-1] == "u":
    print(palabra_o_frase + "!")
else:
    print(palabra_o_frase)


#ACTIVIDAD N°8
nombre_usuario = input("Ingrese su nombre: ")
print ("Ahora debe ingresar el número correspondiente a la opción que desee:")
print ("1. Si quiere su nombre en mayúsculas")
print ("2. Si quiere su nombre en minúsculas")
print ("3. Si quiere su nombre con la primera letra en mayúscula")
opcion = int(input("Ingrese su opción: "))
if opcion == 1:
    print(nombre_usuario.upper())
elif opcion == 2:
    print(nombre_usuario.lower())
elif opcion == 3:
    print(nombre_usuario.title())


#ACTIVIDAD N°9
magnitud = int(input("Ingrese la magnitud de un terremoto:"))
if magnitud < 3: 
    print("Muy leve.")
elif magnitud >= 3 and magnitud < 4:
    print("Leve.")
elif magnitud >= 4 and magnitud < 5:
    print("Moderado.")
elif magnitud >= 5 and magnitud < 6:
    print("Fuerte.")
elif magnitud >=6 and magnitud < 7:
    print("Muy fuerte.")
elif magnitud >= 7:
    print("Extremo.")


#ACTIVIDAD N°10
hemisferio = (input("En que hemisferio se encuentra, Norte o Sur?:")).title()
mes = int(input("en que mes?:")).title()
dia = int(input("que día es?:"))
if hemisferio == "Norte" and (mes == "Diciembre" and dia >= 21) or mes == "Enero" or mes == "Febrero" or (mes == "Marzo" and dia <=20):
    print("Invierno")
elif (mes == "Marzo" and dia >= 21) or mes == "Abril" or mes == "Mayo" or (mes == "Junio" and dia <= 20):
        print("Primavera")
elif (mes == "Junio" and dia >= 21) or mes == "Julio" or mes == "Agosto" or (mes == "Septiembre" and dia <= 20):
    print("Verano")
else:
    print("Otoño")

if hemisferio == "Sur" and (mes == "Diciembre" and dia >= 21) or mes == "Enero" or mes == "Febrero" or (mes == "Marzo" and dia <= 20):
    print("Verano")
elif (mes == "Marzo" and dia >= 21) or mes == "Abril" or mes == "Mayo" or (mes == "Junio" and dia <= 20):
    print("Otoño")
elif (mes == "Junio" and dia >= 21) or mes == "Julio" or mes == "Agosto" or (mes == "Septiembre" and dia <= 20):
    print("Invierno")
else:
    print("Primavera")