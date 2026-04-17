# TP Integrador - Ejercicio 5

print("--- BIENVENIDO A LA ARENA ---")

# Validar nombre
while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre.isalpha():
        break
    else:
        print("Error: Solo se permiten letras.")

# Variables iniciales
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_base = 15
danio_enemigo = 12
turno_jugador = True  # booleano

print("\n=== INICIO DEL COMBATE ===")

# Bucle principal
while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    # -------- TURNO DEL JUGADOR --------
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")

    # Validación
    if not opcion.isdigit():
        print("Error: Ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 3:
        print("Error: opción fuera de rango.")
        continue

    # -------- OPCIÓN 1: ATAQUE PESADO --------
    if opcion == 1:
        if vida_enemigo < 20:
            danio = danio_base * 1.5  # float
        else:
            danio = danio_base

        vida_enemigo -= danio
        print(f"¡Atacaste al enemigo por {danio} puntos de daño!")

    # -------- OPCIÓN 2: RÁFAGA VELOZ --------
    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")

        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    # -------- OPCIÓN 3: CURAR --------
    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 puntos de vida.")
        else:
            print("¡No quedan pociones!")

    # -------- TURNO DEL ENEMIGO --------
    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print(f">> ¡El enemigo te atacó por {danio_enemigo} puntos de daño!")

# -------- RESULTADO FINAL --------
if vida_jugador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")