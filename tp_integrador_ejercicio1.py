# TP Integrador - Ejercicio 1

# Validar nombre (solo letras y no vacío)
while True:
    nombre = input("Ingrese nombre del cliente: ")
    if nombre.isalpha():
        break
    else:
        print("Error: solo letras y no vacío.")



# Validar cantidad de productos (> 0)
while True:
    cantidad = input("Ingrese cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    else:
        print("Error: ingrese un número válido mayor a 0.")

total_sin_descuento = 0
total_con_descuento = 0



# Bucle for para productos
for i in range(cantidad):
    print(f"\nProducto {i+1}")

    # Validar precio
    while True:
        precio = input("Ingrese precio: ")
        if precio.isdigit():
            precio = int(precio)
            break
        else:
            print("Error: ingrese un número válido.")

    total_sin_descuento += precio

    # Validar descuento (S/N)
    while True:
        descuento = input("¿Tiene descuento? (S/N): ").lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Error: ingrese S o N.")

    # Aplicar descuento si corresponde
    if descuento == "s":
        precio_desc = precio * 0.9
    else:
        precio_desc = precio

    total_con_descuento += precio_desc

# Cálculos finales
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

# Resultados
print("\n--- RESULTADOS ---")
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")