def saludar(nombre):
    return f"Hola {nombre}"

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

print(saludar("Alejandro"))
print("IMC de Alejandro:", calcular_imc(75, 1.75))