# TP 2 - Estructuras Condicionales



# Ejercicio 1
#------------------------------------
print("\n=== Ejercicio 1 ===")

edad = int(input("Ingrese su edad: "))

if edad > 18:
    print("Es mayor de edad")



# Ejercicio 2
#------------------------------------
print("\n=== Ejercicio 2 ===")

nota = float(input("Ingrese su nota: "))

if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")



# Ejercicio 3
#------------------------------------
print("\n=== Ejercicio 3 ===")

numero = int(input("Ingrese un número: "))

if numero % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor, ingrese un número par")



# Ejercicio 4
#------------------------------------
print("\n=== Ejercicio 4 ===")

edad = int(input("Ingrese su edad: "))

if edad < 12:
    print("Niño/a")
elif edad < 18:
    print("Adolescente")
elif edad < 30:
    print("Adulto/a joven")
else:
    print("Adulto/a")



# Ejercicio 5
#------------------------------------
print("\n=== Ejercicio 5 ===")

contraseña = input("Ingrese una contraseña: ")

if 8 <= len(contraseña) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")



# Ejercicio 6
#------------------------------------
print("\n=== Ejercicio 6 ===")

consumo = float(input("Ingrese su consumo en kWh: "))

if consumo < 150:
    print("Consumo bajo")
elif consumo <= 300:
    print("Consumo medio")
else:
    print("Consumo alto")

if consumo > 500:
    print("Considere medidas de ahorro energético")



# Ejercicio 7
#------------------------------------
print("\n=== Ejercicio 7 ===")

texto = input("Ingrese una palabra o frase: ")

if texto[-1].lower() in "aeiou":
    print(texto + "!")
else:
    print(texto)



# Ejercicio 8
#------------------------------------
print("\n=== Ejercicio 8 ===")

nombre = input("Ingrese su nombre: ")
opcion = int(input("Ingrese 1, 2 o 3: "))

if opcion == 1:
    print(nombre.upper())
elif opcion == 2:
    print(nombre.lower())
elif opcion == 3:
    print(nombre.title())
else:
    print("Opción inválida")



# Ejercicio 9
#------------------------------------
print("\n=== Ejercicio 9 ===")

magnitud = float(input("Ingrese la magnitud del terremoto: "))

if magnitud < 3:
    print("Muy leve")
elif magnitud < 4:
    print("Leve")
elif magnitud < 5:
    print("Moderado")
elif magnitud < 6:
    print("Fuerte")
elif magnitud < 7:
    print("Muy Fuerte")
else:
    print("Extremo")



# Ejercicio 10
#------------------------------------
print("\n=== Ejercicio 10 ===")

hemisferio = input("Ingrese hemisferio (N/S): ").upper()
mes = int(input("Ingrese el mes (1-12): "))
dia = int(input("Ingrese el día: "))

if hemisferio == "N":
    if (mes == 12 and dia >= 21) or (mes <= 3 and (mes < 3 or dia <= 20)):
        print("Invierno")
    elif (mes == 3 and dia >= 21) or (mes <= 6 and (mes < 6 or dia <= 20)):
        print("Primavera")
    elif (mes == 6 and dia >= 21) or (mes <= 9 and (mes < 9 or dia <= 20)):
        print("Verano")
    else:
        print("Otoño")

elif hemisferio == "S":
    if (mes == 12 and dia >= 21) or (mes <= 3 and (mes < 3 or dia <= 20)):
        print("Verano")
    elif (mes == 3 and dia >= 21) or (mes <= 6 and (mes < 6 or dia <= 20)):
        print("Otoño")
    elif (mes == 6 and dia >= 21) or (mes <= 9 and (mes < 9 or dia <= 20)):
        print("Invierno")
    else:
        print("Primavera")

else:
    print("Hemisferio inválido")