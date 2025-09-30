def presentar_persona(nombre="Usuario", edad=None, *aficiones):
    mensaje = f"{nombre}"
    if edad is not None:
        mensaje += f" tiene {edad} años"
    if aficiones:
        mensaje += " y le gusta: " + ", ".join(aficiones)
    print(mensaje)

presentar_persona("Ana", 25, "leer", "correr", "viajar")
presentar_persona("Carlos", 30, "beber")
presentar_persona("Marta", 30, "cine", "música")
presentar_persona()
