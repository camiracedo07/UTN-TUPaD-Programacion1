# TP Integrador - Ejercicio 4

# Nombre del agente (validación)
while True:
    agente = input("Nombre del agente: ")
    if agente.isalpha():
        break
    else:
        print("Error: solo letras.")

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0  # para regla anti-spam

# Bucle principal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    # Bloqueo por alarma
    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma. DERROTA.")
        break

    print("\n--- ESTADO ---")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3 | Alarma: {alarma}")

    print("\n1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opción: ")

    # Validación
    if not opcion.isdigit():
        print("Error: ingrese un número.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 3:
        print("Error: fuera de rango.")
        continue

    # ---------------- FORZAR ----------------
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # Regla anti-spam
        if racha_forzar == 3:
            print("Forzaste 3 veces seguidas. Se activó la alarma.")
            alarma = True
            continue

        # Riesgo de alarma
        if energia < 40:
            while True:
                riesgo = input("Riesgo de alarma (1-3): ")
                if riesgo.isdigit() and int(riesgo) in [1, 2, 3]:
                    riesgo = int(riesgo)
                    break
                else:
                    print("Error: ingrese 1, 2 o 3.")

            if riesgo == 3:
                print("Se activó la alarma.")
                alarma = True

        # Si no hay alarma, abre cerradura
        if not alarma:
            cerraduras_abiertas += 1
            print("Cerradura abierta.")

    # ---------------- HACKEAR ----------------
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0  # corta racha

        print("Hackeando...")

        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Cerradura abierta por hackeo.")

    # ---------------- DESCANSAR ----------------
    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0  # corta racha

        if alarma:
            energia -= 10
            print("Descansar con alarma activa consume energía extra.")

        print("Recuperaste energía.")

# ---------------- RESULTADO FINAL ----------------
if cerraduras_abiertas == 3:
    print(f"\n VICTORIA, {agente} abrió la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print(f"\n DERROTA, {agente} se quedó sin recursos.")