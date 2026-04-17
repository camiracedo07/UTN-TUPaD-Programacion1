# TP Integrador - Ejercicio 2


# Credenciales fijas
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False


# LOGIN (máximo 3 intentos)
while intentos < 3:
    print(f"\nIntento {intentos + 1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1


# Si falla 3 veces
if not acceso:
    print("Cuenta bloqueada.")


# MENÚ (solo si accede)
while acceso:
    print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")

    opcion = input("Opción: ")

    # Validación: que sea número
    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)

    # Validación: rango 1-4
    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.")
        continue

    # Opciones del menú
    if opcion == 1:
        print("Estado: Inscripto")

    elif opcion == 2:
        while True:
            nueva = input("Nueva clave: ")

            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
                continue

            confirmacion = input("Confirmar clave: ")

            if nueva != confirmacion:
                print("Error: las claves no coinciden.")
            else:
                clave_correcta = nueva
                print("Clave cambiada correctamente.")
                break

    elif opcion == 3:
        print("¡Seguí así, estás cada vez más cerca de lograrlo!")

    elif opcion == 4:
        print("Saliendo del sistema...")
        break