from persistencia import cargar_datos


def listar_gastos():
    datos = cargar_datos()

    for gasto in datos["gasto"]:
        print(f"\nCategoría: {gasto['categoria']}")
        print(f"Descripción: {gasto['descripcion']}")
        print(f"Valor: ${gasto['valor']}")
        print("-" * 30)