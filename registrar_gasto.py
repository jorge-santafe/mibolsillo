from persistencia import cargar_datos, guardar_datos


def registrar_gasto():
    print("\n======= REGISTRAR GASTO =======")
    print("""Seleccione una categoría: 
1. Comida
2. Transporte
3. Servicios
4. Salud
5. Comercios
6. Otros
          """)
    opcion_categoria = int(input("Opción: "))
    match opcion_categoria:
        case 1:
            categoria = "Comida"
        case 2:
            categoria = "Transporte"
        case 3:
            categoria = "Servicios"
        case 4:
            categoria = "Salud"
        case 5:
            categoria = "Comercios"
        case 6:
            categoria = "Otros"
        case _:
            print("Categoría no válida")
            return

    descripcion = input("Descripción: ").strip()
    while True:
        try:
            valor = int(input("Valor: "))

            if valor <= 0:
                print("El valor debe ser mayor a cero.")
                continue

            break

        except ValueError:
            print("Debe ingresar un número entero válido.")

    nuevo_gasto = {"categoria": categoria, "descripcion": descripcion, "valor": valor}
    datos = cargar_datos()
    datos["gasto"].append(nuevo_gasto)
    guardar_datos(datos)
    print("Se registro el gasto correctamente")
