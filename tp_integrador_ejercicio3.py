# TP Integrador - Ejercicio 3

# Validar nombre del operador
while True:
    operador = input("Ingrese nombre del operador: ")
    if operador.isalpha():
        break
    else:
        print("Error: solo letras.")

# Turnos (vacíos)
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

# MENÚ
while True:
    print("\n1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen")
    print("5) Salir")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Error: fuera de rango.")
        continue

    # ---------------- RESERVAR ----------------
    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        dia = int(dia)

        # nombre paciente
        while True:
            nombre = input("Nombre del paciente: ")
            if nombre.isalpha():
                break
            else:
                print("Error: solo letras.")

        # LUNES
        if dia == 1:
            if nombre in (lunes1, lunes2, lunes3, lunes4):
                print("Error: paciente repetido.")
            elif lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("No hay turnos disponibles.")

        # MARTES
        else:
            if nombre in (martes1, martes2, martes3):
                print("Error: paciente repetido.")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("No hay turnos disponibles.")

    # ---------------- CANCELAR ----------------
    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        dia = int(dia)

        while True:
            nombre = input("Nombre del paciente: ")
            if nombre.isalpha():
                break
            else:
                print("Error: solo letras.")

        # LUNES
        if dia == 1:
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("Paciente no encontrado.")

        # MARTES
        else:
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("Paciente no encontrado.")

    # ---------------- VER AGENDA ----------------
    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        dia = int(dia)

        if dia == 1:
            print("\n--- LUNES ---")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\n--- MARTES ---")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    # ---------------- RESUMEN ----------------
    elif opcion == 4:
        ocupados_lunes = sum([lunes1 != "", lunes2 != "", lunes3 != "", lunes4 != ""])
        ocupados_martes = sum([martes1 != "", martes2 != "", martes3 != ""])

        print("\n--- RESUMEN ---")
        print(f"Lunes: {ocupados_lunes} ocupados, {4 - ocupados_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados, {3 - ocupados_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos.")

    # ---------------- SALIR ----------------
    elif opcion == 5:
        print("Sistema cerrado.")
        break