nombre = input("Introduce tu nombre: ")

while True:
    try:
        edad = int(input("Introduce tu edad: "))
        break
    except ValueError:
        print("La edad debe ser un número entero.")

while True:
    try:
        altura = float(input("Introduce tu altura en metros (ej: 1.75): "))
        break
    except ValueError:
        print("La altura debe ser un número decimal.")

print(f"Hola {nombre}, tienes {edad} años y mides {altura} metros.")
print("Tipo de dato nombre:", type(nombre))
print("Tipo de dato edad:", type(edad))
print("Tipo de dato altura:", type(altura))
