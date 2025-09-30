import emoji

print(emoji.emojize("¡Buenos días! :sparkles:", language="alias"))

def calcular_imc_con_emoji(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5:
        estado = "Bajo peso " + emoji.emojize(":carrot:", language="alias")
    elif imc < 25:
        estado = "Normal " + emoji.emojize(":muscle:", language="alias")
    else:
        estado = "Sobrepeso " + emoji.emojize(":pizza:", language="alias")
    return estado

print("Estado:", calcular_imc_con_emoji(70, 1.75))
