from persistencia import cargar_datos


def ver_total():
    datos = cargar_datos()
    total = 0

    for gasto in datos["gasto"]:
        total += gasto["valor"]

    return total
