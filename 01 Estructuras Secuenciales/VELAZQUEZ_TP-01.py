#Ejercicio 1
print("Hola Mundo!")

print("////////////////////////////")

#Ejercicio 2
nombre = input("Ingrese su nombre: ")
print(f"Hola {nombre}!")

print("////////////////////////////")

#Ejercicio 3
nombreUsuario = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = input("Ingrese su edad: ")
residencia = input("Ingrese su lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}.")

print("////////////////////////////")

#Ejercicio 4
radioCirculo = float(input("Ingrese el radio de un círculo: "))
area = 3.14 * radioCirculo ** 2
perimetro = 2 * 3.14 * radioCirculo
print(f"El área del círculo es: {area}")
print(f"El perímetro del círculo es: {perimetro}")

print("////////////////////////////")

#Ejercicio 5
segundos = int(input("Ingrese una cantidad de segundos: "))
horas = segundos / 3600
print(f"{segundos} segundos equivalen a {horas} horas.")

print("////////////////////////////")

#Ejercicio 6
tablaNumero = int(input("Ingrese un número: "))
print(tablaNumero*1)
print(tablaNumero*2)
print(tablaNumero*3)
print(tablaNumero*4)
print(tablaNumero*5)
print(tablaNumero*6)
print(tablaNumero*7)
print(tablaNumero*8)
print(tablaNumero*9)
print(tablaNumero*10)

print("////////////////////////////")

#Ejercicio 7
print("Ingrese dos números distintos de 0.")
numeroA = int(input("primer número: "))
numeroB = int(input("segundo número: "))
print(f"La suma es: {numeroA + numeroB}")
print(f"La resta es: {numeroA - numeroB}")
print(f"La multiplicación es: {numeroA * numeroB}")
print(f"La división es: {numeroA / numeroB}")

print("////////////////////////////")

#Ejercicio 8
altura = float(input("Ingrese su altura: "))
peso = float(input("Ingrese su peso: "))
imc = peso / (altura ** 2)
print(f"Su IMC es: {imc}")

print("////////////////////////////")

#Ejercicio 9
temperaturaCelsius = float(input("Ingrese una temperatura en grados Celsius: "))
temperaturaFahrenheit = (temperaturaCelsius * 9/5) + 32
print(f"La temperatura en grados Fahrenheit es: {temperaturaFahrenheit}")

print("////////////////////////////")

#Ejercicio 10 
print("Ingrese tres números:")
numero1 = int(input("primer número: "))
numero2 = int(input("segundo número: "))
numero3 = int(input("tercer número: "))
print(f"El promedio de los tres números es: {(numero1 + numero2 + numero3) / 3}")

