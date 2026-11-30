
#EJERCICIO N°1 -"CAJA DEL KIOSCO"

nombre = input("Cliente: ")
while not nombre.isalpha():
    print("Error: El nombre ingresado solo debe contener letras y no puede quedar vacío.")
    nombre = input("Cliente: ")

cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) == 0:
    print("Error: Ingrese un número entero positivo mayor a cero.")
    cantidad = input("Cantidad de productos: ")

cantidad_productos = int(cantidad)

total_sin_descuentos = 0
total_con_descuentos = 0.0

for i in range(1, cantidad_productos + 1):
    precio_producto = input(f"Producto {i} - Precio: ")
    while not precio_producto.isdigit():
        print("Error: Ingrese un precio válido (número entero).")
        precio_producto = input(f"Producto {i} - Precio: ")
    
    precio = int(precio_producto)
    total_sin_descuentos += precio
    
    tiene_descuento = input("Descuento (S/N): ").lower()
    while tiene_descuento != 's' and tiene_descuento != 'n':
        print("Error: Ingrese 'S' o 'N'.")
        tiene_descuento = input("Descuento (S/N): ").lower()
    
    if tiene_descuento == 's':
        precio_final = precio * 0.90
    else:
        precio_final = float(precio)
        
    total_con_descuentos += precio_final

ahorro = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad_productos

print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
