import emoji

ejemplos = [
    (5, "+", 3),      
    (10, "-", 4),     
    (6, "*", 7),      
    (20, "/", 5),     
    (5, "/", 0),     
    (5, "^", 2)      
]

def calcular(num1, operador, num2):
    if operador == "+":
        resultado = num1 + num2
        simbolo = ":heavy_plus_sign:"
    elif operador == "-":
        resultado = num1 - num2
        simbolo = ":heavy_minus_sign:"
    elif operador == "*":
        resultado = num1 * num2
        simbolo = ":heavy_multiplication_x:"
    elif operador == "/":
        if num2 == 0:
            return emoji.emojize(":warning: No se puede dividir entre 0 :no_entry:", language="alias")
        resultado = num1 / num2
        simbolo = ":heavy_division_sign:"
    else:
        return emoji.emojize(f":warning: Operador '{operador}' no reconocido :thinking_face:", language="alias")
    
    return emoji.emojize(f"Resultado: {num1} {simbolo} {num2} = {resultado} :sparkles:", language="alias")

for num1, operador, num2 in ejemplos:
    print(calcular(num1, operador, num2))
