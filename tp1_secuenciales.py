# TP 1 - Estructuras Secuenciales


# Ejercicio 1
#------------------------------------
print("Hola Mundo!")


# Ejercicio 2
#------------------------------------
print("\n--- Ejercicio 2 ---")
nombre = input("Ingrese su nombre: ")
print(f"Hola {nombre}!")


# Ejercicio 3
#------------------------------------
print("\n--- Ejercicio 3 ---")
nombre = input("Nombre: ")
apellido = input("Apellido: ")
edad = input("Edad: ")
pais = input("Lugar de residencia: ")

print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {pais}")


# Ejercicio 4
#------------------------------------
print("\n--- Ejercicio 4 ---")
radio = float(input("Ingrese el radio del círculo: "))

area = 3.1416 * radio ** 2
perimetro = 2 * 3.1416 * radio

print(f"Área: {area}")
print(f"Perímetro: {perimetro}")


# Ejercicio 5
#------------------------------------
print("\n--- Ejercicio 5 ---")
segundos = int(input("Ingrese la cantidad de segundos: "))

horas = segundos / 3600

print(f"Equivale a {horas} horas")


# Ejercicio 6
#------------------------------------
print("\n--- Ejercicio 6 ---")
num = int(input("Ingrese un número: "))

print(f"{num} x 1 = {num * 1}")
print(f"{num} x 2 = {num * 2}")
print(f"{num} x 3 = {num * 3}")
print(f"{num} x 4 = {num * 4}")
print(f"{num} x 5 = {num * 5}")
print(f"{num} x 6 = {num * 6}")
print(f"{num} x 7 = {num * 7}")
print(f"{num} x 8 = {num * 8}")
print(f"{num} x 9 = {num * 9}")
print(f"{num} x 10 = {num * 10}")


# Ejercicio 7
#------------------------------------
print("\n--- Ejercicio 7 ---")
a = int(input("Ingrese el primer número (distinto de 0): "))
b = int(input("Ingrese el segundo número (distinto de 0): "))

print(f"Suma: {a + b}")
print(f"Resta: {a - b}")
print(f"Multiplicación: {a * b}")
print(f"División: {a / b}")


# Ejercicio 8
#------------------------------------
print("\n--- Ejercicio 8 ---")
peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su altura en metros: "))

imc = peso / (altura ** 2)

print(f"Su IMC es: {imc}")


# Ejercicio 9
#------------------------------------
print("\n--- Ejercicio 9 ---")
celsius = float(input("Ingrese la temperatura en Celsius: "))

fahrenheit = (9/5) * celsius + 32

print(f"Equivale a {fahrenheit} °F")


# Ejercicio 10
#------------------------------------
print("\n--- Ejercicio 10 ---")
n1 = float(input("Ingrese el primer número: "))
n2 = float(input("Ingrese el segundo número: "))
n3 = float(input("Ingrese el tercer número: "))

promedio = (n1 + n2 + n3) / 3

print(f"El promedio es: {promedio}")